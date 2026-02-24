"""
URL configuration for scoring app
"""
from django.urls import path
from . import views

app_name = 'scoring'

urlpatterns = [
    # Quiz submission endpoint
    path('submit/<str:chapter>/', views.quiz_submission_view, name='submit'),
    
    # Result display endpoint
    path('result/<int:score_id>/', views.result_view, name='result'),
]
