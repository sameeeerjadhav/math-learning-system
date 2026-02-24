"""
URL configuration for admin_panel app
"""
from django.urls import path
from .views import (
    AdminDashboardView,
    QuestionCreateView,
    QuestionListView,
    QuestionUpdateView,
    QuestionDeleteView,
    ChapterListView,
    ChapterCreateView,
    ChapterUpdateView,
    ChapterDeleteView
)

app_name = 'admin_panel'

urlpatterns = [
    path('', AdminDashboardView.as_view(), name='admin_dashboard'),
    path('questions/', QuestionListView.as_view(), name='question_list'),
    path('questions/create/', QuestionCreateView.as_view(), name='question_create'),
    path('questions/<int:question_id>/edit/', QuestionUpdateView.as_view(), name='question_update'),
    path('questions/<int:question_id>/delete/', QuestionDeleteView.as_view(), name='question_delete'),
    path('chapters/', ChapterListView.as_view(), name='chapter_list'),
    path('chapters/create/', ChapterCreateView.as_view(), name='chapter_create'),
    path('chapters/<int:chapter_id>/edit/', ChapterUpdateView.as_view(), name='chapter_update'),
    path('chapters/<int:chapter_id>/delete/', ChapterDeleteView.as_view(), name='chapter_delete'),
]
