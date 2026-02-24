"""
URL configuration for ranking app
"""
from django.urls import path
from ranking import views

app_name = 'ranking'

urlpatterns = [
    path('', views.ranking_view, name='ranking'),
]
