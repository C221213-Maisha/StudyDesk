from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from study_repository.models import File

from .ai_quiz import QuizGenerationError, extract_pdf_text, generate_quiz_questions
from .models import Choice, Question, Quiz

NUM_QUESTIONS = 5


@login_required
def generate_quiz(request, file_id):
    if request.method != "POST":
        return redirect('study_repository:home')

    file_obj = get_object_or_404(File, id=file_id, owner=request.user)

    if not file_obj.name.lower().endswith('.pdf'):
        messages.error(request, "AI quizzes can currently only be generated from PDF files.")
        return _back_to_folder(file_obj)

    try:
        text = extract_pdf_text(file_obj.file)
        questions_data = generate_quiz_questions(text, num_questions=NUM_QUESTIONS)
    except QuizGenerationError as exc:
        messages.error(request, str(exc))
        return _back_to_folder(file_obj)

    with transaction.atomic():
        quiz = Quiz.objects.create(
            file=file_obj,
            owner=request.user,
            title=f"Quiz: {file_obj.name}",
        )
        for order, q in enumerate(questions_data):
            question = Question.objects.create(quiz=quiz, text=q["question"], order=order)
            for c_order, choice in enumerate(q["choices"]):
                Choice.objects.create(
                    question=question,
                    text=choice["text"],
                    is_correct=bool(choice.get("is_correct")),
                    order=c_order,
                )

    messages.success(request, "Quiz generated! Good luck.")
    return redirect('quiz:take', quiz_id=quiz.id)


def _back_to_folder(file_obj):
    if file_obj.folder_id:
        return redirect('study_repository:home', folder_id=file_obj.folder_id)
    return redirect('study_repository:home')


@login_required
def take_quiz(request, quiz_id):
    quiz = get_object_or_404(Quiz, id=quiz_id, owner=request.user)
    questions = quiz.questions.prefetch_related('choices').all()

    if request.method == "POST":
        score = 0
        results = []
        for question in questions:
            selected_id = request.POST.get(f"question_{question.id}")
            correct_choice = next((c for c in question.choices.all() if c.is_correct), None)
            is_correct = str(correct_choice.id) == selected_id if correct_choice else False
            if is_correct:
                score += 1
            results.append({
                'question': question,
                'selected_id': int(selected_id) if selected_id else None,
                'correct_choice': correct_choice,
                'is_correct': is_correct,
            })
        return render(request, 'quiz/quiz_result.html', {
            'quiz': quiz,
            'results': results,
            'score': score,
            'total': questions.count(),
            'active_nav': 'repository',
        })

    return render(request, 'quiz/quiz_take.html', {
        'quiz': quiz,
        'questions': questions,
        'active_nav': 'repository',
    })


@login_required
def quiz_list(request):
    quizzes = Quiz.objects.filter(owner=request.user).select_related('file')
    return render(request, 'quiz/quiz_list.html', {
        'quizzes': quizzes,
        'active_nav': 'repository',
    })
