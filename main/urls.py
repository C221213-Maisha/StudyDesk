# main/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_before_login, name='index_before_login'),
    path('index/', views.index, name='index'),
    path('time-and-study-methods/', views.time_and_study_methods, name='time_and_study_methods'),
]
