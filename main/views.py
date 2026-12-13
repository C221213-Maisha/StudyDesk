import datetime

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from create_schedule.models import ClassSchedule
from goals.models import Goal
from quiz.models import Quiz
from study_repository.models import File


def index_before_login(request):
    """Public landing page for signed-out visitors."""
    return render(request, 'index_before_login.html')


@login_required
def index(request):
    """Dashboard shown right after login: today's classes, upcoming goals and recent files."""
    today = datetime.date.today()
    today_name = today.strftime('%A')

    todays_classes = sorted(
        ClassSchedule.objects.filter(user=request.user, day=today_name),
        key=lambda c: c.class_time,
    )
    goals = Goal.objects.filter(user=request.user)
    open_goals = goals.filter(completed=False).order_by('due_date')
    total_goals = goals.count()
    done_goals = total_goals - open_goals.count()

    return render(request, 'index.html', {
        'active_nav': 'dashboard',
        'today': today,
        'todays_classes': todays_classes,
        'upcoming_goals': open_goals[:4],
        'open_goal_count': open_goals.count(),
        'overdue_count': open_goals.filter(due_date__lt=today).count(),
        'goal_progress': round(done_goals / total_goals * 100) if total_goals else 0,
        'recent_files': File.objects.filter(owner=request.user).select_related('folder').order_by('-uploaded_at')[:5],
        'file_count': File.objects.filter(owner=request.user).count(),
        'class_count': ClassSchedule.objects.filter(user=request.user).count(),
        'quiz_count': Quiz.objects.filter(owner=request.user).count(),
    })


@login_required
def time_and_study_methods(request):
    return render(request, 'time-and-study-methods.html', {'active_nav': 'tips'})
