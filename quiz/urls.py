"""
URL configuration for quiz app
"""
from django.urls import path
from . import views

app_name = 'quiz'

urlpatterns = [
    path('class-selection/', views.class_selection_view, name='class_selection'),
    path('chapters/', views.chapter_list_view, name='chapter_list'),
    path('concept/<str:chapter>/', views.concept_view, name='concept'),
    path('<str:chapter>/', views.quiz_view, name='quiz'),
    # Additional URLs will be added as views are implemented
]
