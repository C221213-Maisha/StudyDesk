from django.urls import path

from . import views

app_name = 'quiz'

urlpatterns = [
    path('generate/<int:file_id>/', views.generate_quiz, name='generate'),
    path('<int:quiz_id>/', views.take_quiz, name='take'),
    path('', views.quiz_list, name='list'),
]
