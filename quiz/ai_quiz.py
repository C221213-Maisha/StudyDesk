"""
Helpers that turn an uploaded PDF into an AI-generated multiple-choice quiz.

extract_pdf_text() pulls text out of the PDF with pypdf.
generate_quiz_questions() sends that text to the Gemini API and asks for
a strict JSON quiz back, which we then validate before saving to the DB.
"""
import json
import re
import time

from django.conf import settings
from pypdf import PdfReader

# Keep the excerpt sent to the model bounded, both for cost and because most
# course PDFs have far more text than is needed to write a good quiz.
MAX_CHARS_TO_MODEL = 14000

# Transient errors worth retrying (server overload, rate limit, gateway hiccups).
RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}
MAX_RETRIES = 3
RETRY_BASE_DELAY_SECONDS = 1  # backs off 1s, 2s, 4s...


class QuizGenerationError(Exception):
    """Raised when a PDF can't be read, or the AI response can't be used."""


def extract_pdf_text(file_field, max_chars=MAX_CHARS_TO_MODEL):
    """Extract plain text from a Django FileField pointing at a PDF."""
    try:
        file_field.open('rb')
        reader = PdfReader(file_field)
        pages_text = []
        for page in reader.pages:
            pages_text.append(page.extract_text() or "")
        text = "\n".join(pages_text).strip()
    except Exception as exc:
        raise QuizGenerationError(f"Couldn't read text from this PDF: {exc}")
    finally:
        try:
            file_field.close()
        except Exception:
            pass

    if not text:
        raise QuizGenerationError(
            "No extractable text was found in this PDF. It may be a scanned "
            "image without a text layer."
        )
    return text[:max_chars]


def _extract_json_block(raw_text):
    """The model should return pure JSON, but strip code fences defensively."""
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(json)?", "", cleaned).strip()
    cleaned = re.sub(r"```$", "", cleaned).strip()
    return cleaned


def _is_retryable(exc):
    """True if `exc` looks like a transient error worth retrying."""
    code = getattr(exc, "code", None)
    if code in RETRYABLE_STATUS_CODES:
        return True
    # Some google-genai errors surface the status as text instead of/along
    # with a numeric code, so fall back to a substring check.
    message = str(exc)
    return any(str(c) in message for c in RETRYABLE_STATUS_CODES) or "UNAVAILABLE" in message


def _call_gemini_with_retry(client, model, prompt, config):
    """Call generate_content, retrying transient failures with backoff."""
    last_exc = None
    for attempt in range(MAX_RETRIES):
        try:
            return client.models.generate_content(
                model=model,
                contents=prompt,
                config=config,
            )
        except Exception as exc:
            last_exc = exc
            if _is_retryable(exc) and attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_BASE_DELAY_SECONDS * (2 ** attempt))
                continue
            raise QuizGenerationError(f"The AI request failed: {exc}")
    # Shouldn't be reachable, but keep a safety net.
    raise QuizGenerationError(f"The AI request failed: {last_exc}")


def generate_quiz_questions(source_text, num_questions=5):
    """
    Call the Gemini API to turn `source_text` into `num_questions`
    multiple-choice questions. Returns a list of dicts:
        [{"question": str, "choices": [{"text": str, "is_correct": bool}, ...]}]
    Raises QuizGenerationError on any failure (missing key, bad response, etc).

    Uses Google AI Studio's free tier (no billing required) - see
    https://aistudio.google.com to get a key.

    Transient server errors (overload, rate limiting, gateway hiccups) are
    retried automatically with exponential backoff before giving up.
    """
    api_key = settings.GEMINI_API_KEY
    if not api_key:
        raise QuizGenerationError(
            "AI quiz generation isn't configured yet. Get a free key at "
            "https://aistudio.google.com and set GEMINI_API_KEY in your .env "
            "file (see .env.example)."
        )

    try:
        from google import genai
        from google.genai import types
    except ImportError:
        raise QuizGenerationError(
            "The 'google-genai' Python package isn't installed. Run: "
            "pip install google-genai"
        )

    client = genai.Client(api_key=api_key)

    quiz_schema = {
        "type": "object",
        "properties": {
            "questions": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "question": {"type": "string"},
                        "choices": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "text": {"type": "string"},
                                    "is_correct": {"type": "boolean"},
                                },
                                "required": ["text", "is_correct"],
                            },
                        },
                    },
                    "required": ["question", "choices"],
                },
            },
        },
        "required": ["questions"],
    }

    prompt = f"""You are a quiz generator for a university student studying from their own notes.

Read the study material excerpt below and write exactly {num_questions} multiple-choice questions that test understanding of it. Each question must have exactly 4 answer choices, with exactly one marked correct. Base every question only on the material given; do not invent facts that aren't supported by it.

Respond with ONLY valid JSON matching this exact schema, no markdown fences, no commentary before or after:
{{
  "questions": [
    {{
      "question": "question text",
      "choices": [
        {{"text": "choice text", "is_correct": true}},
        {{"text": "choice text", "is_correct": false}},
        {{"text": "choice text", "is_correct": false}},
        {{"text": "choice text", "is_correct": false}}
      ]
    }}
  ]
}}

Study material:
\"\"\"
{source_text}
\"\"\"
"""

    config = types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=quiz_schema,
        max_output_tokens=8192,
    )

    response = _call_gemini_with_retry(
        client, model="gemini-3.5-flash", prompt=prompt, config=config
    )

    try:
        raw_text = response.text or ""
    except Exception:
        # Can happen if the response was blocked (e.g. safety filters) and
        # .text has no valid content to return.
        raw_text = ""

    if not raw_text.strip():
        finish_reason = None
        try:
            finish_reason = response.candidates[0].finish_reason
        except Exception:
            pass
        raise QuizGenerationError(
            f"The AI returned an empty response (finish_reason={finish_reason}). "
            "Try again, or use a shorter PDF."
        )

    try:
        payload = json.loads(_extract_json_block(raw_text))
        questions = payload["questions"]
        if not questions:
            raise ValueError("empty questions list")
        for q in questions:
            if not q.get("question") or len(q.get("choices", [])) != 4:
                raise ValueError("each question needs exactly 4 choices")
            if sum(1 for c in q["choices"] if c.get("is_correct")) != 1:
                raise ValueError("each question needs exactly one correct choice")
    except (json.JSONDecodeError, KeyError, ValueError, TypeError) as exc:
        raise QuizGenerationError(f"The AI response wasn't a valid quiz: {exc}")

    return questions