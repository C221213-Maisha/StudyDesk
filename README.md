# Study Desk (Study Management Tool)

A web-based application designed to help students effectively manage their study
schedules, assignments, and deadlines. Log your class schedule, organize course
materials, track goals and deadlines, and generate AI quizzes from your own notes.

## Features

1. **User Authentication** — secure sign-up and login.
2. **Class Schedule** — log class timings and view your week at a glance.
3. **Study Repository** — organize notes and files into folders (Drive-style),
   with drag-and-drop upload.
4. **AI Quiz Generation** — turn any uploaded PDF into a 5-question multiple-choice
   quiz, generated with the Gemini API, that you can take and get scored on instantly.
5. **Goal Tracking** — create goals with due dates and track completion progress.
6. **Study Techniques** — a quick reference on time management and study methods.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in real values:
   ```bash
   cp .env.example .env
   ```
   - `DJANGO_SECRET_KEY`: any long random string for local dev.
   - `EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD`: a Gmail address and an
     [App Password](https://myaccount.google.com/apppasswords) (not your real
     Gmail password).
   - `GEMINI_API_KEY`: required for the AI quiz feature. Get a **free** key
     (no billing required) at [aistudio.google.com](https://aistudio.google.com).
     Note: on the free tier, Google may use your prompts to improve their
     models, so avoid uploading anything sensitive if that matters to you.

   **Never commit your real `.env` file.** It's already in `.gitignore`.

3. Run migrations and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```

4. Visit `http://127.0.0.1:8000/`.

## Notes on the AI quiz feature

- Only works on PDFs that have a real text layer (not scanned images without OCR).
- Generates exactly 5 multiple-choice questions per quiz, each with one correct
  answer, based only on the content of that PDF.
- If `GEMINI_API_KEY` isn't set, generating a quiz will show a clear error
  message instead of crashing.
