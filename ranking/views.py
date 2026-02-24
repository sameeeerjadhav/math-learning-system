"""
Ranking views for displaying student leaderboards

This module provides views for displaying class-wise rankings
based on total quiz scores.

Validates: Requirements 13.3, 13.4
"""
from django.shortcuts import render
from authentication.views import login_required
from ranking.utils import RankingCalculator


@login_required
def ranking_view(request):
    """
    Display class-wise leaderboard for logged-in student
    
    Shows:
    - Top-ranked students in the same class
    - Rank, student name, and total score
    - Highlights current user's rank
    
    Validates: Requirements 13.3, 13.4
    """
    # Get selected class from session
    selected_class = request.session.get('selected_class')
    
    # If no class selected, redirect to class selection
    if not selected_class:
        from django.shortcuts import redirect
        return redirect('quiz:class_selection')
    
    # Calculate rankings for the class
    rankings = RankingCalculator.calculate_rankings(selected_class)
    
    # Get current user ID to highlight their rank
    current_user_id = request.session['user_id']
    
    # Add rank numbers to each student
    for index, student in enumerate(rankings, start=1):
        student['rank'] = index
        student['is_current_user'] = (student['user_id'] == current_user_id)
    
    context = {
        'rankings': rankings,
        'selected_class': selected_class,
        'current_user_id': current_user_id
    }
    
    return render(request, 'ranking/ranking.html', context)
