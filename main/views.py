from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def index_before_login(request):
    """Public landing page for signed-out visitors."""
    return render(request, 'index_before_login.html')


@login_required
def index(request):
    """Dashboard shown right after login."""
    return render(request, 'index.html', {'active_nav': 'dashboard'})


@login_required
def time_and_study_methods(request):
    return render(request, 'time-and-study-methods.html', {'active_nav': 'tips'})
