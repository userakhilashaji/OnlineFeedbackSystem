from django.urls import path
from . import views

urlpatterns = [
    path('give-feedback/', views.give_feedback, name='give_feedback'),
    path('feedback-report/', views.feedback_report, name='feedback_report'),
]