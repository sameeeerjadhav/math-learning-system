from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from authentication.views import login_required
from authentication.models import User
from .models import Score
from .utils import ScoreCalculator


@login_required
def quiz_submission_view(request, chapter):
    """
    Handle quiz submission and scoring
    
    Process:
    1. Calculate score using ScoreCalculator
    2. Calculate time_taken from session start_time
    3. Create Score record in database
    4. Clear quiz session data
    5. Redirect to result page
    
    Validates: Requirements 9.4, 10.3
    """
    # Get quiz session data
    quiz_data = request.session.get('quiz')
    
    # Validate quiz session exists
    if not quiz_data or quiz_data.get('chapter') != chapter:
        messages.error(request, 'No active quiz session found.')
        return redirect('/quiz/chapters/')
    
    # Get user from session
    user_id = request.session.get('user_id')
    user = get_object_or_404(User, id=user_id)
    
    # Calculate score using ScoreCalculator
    question_ids = quiz_data['question_ids']
    answers = quiz_data['answers']
    total_score = ScoreCalculator.calculate_score(question_ids, answers)
    
    # Calculate time_taken from session start_time
    start_time_str = quiz_data['start_time']
    start_time = datetime.fromisoformat(start_time_str)
    end_time = timezone.now()
    
    # Make start_time timezone-aware if it isn't already
    if timezone.is_naive(start_time):
        start_time = timezone.make_aware(start_time)
    
    time_taken_seconds = int((end_time - start_time).total_seconds())
    
    # Get selected class from session
    selected_class = request.session.get('selected_class')
    
    # Create Score record in database
    score_record = Score.objects.create(
        user=user,
        chapter=chapter,
        score=total_score,
        time_taken=time_taken_seconds
    )
    
    # Clear quiz session data
    if 'quiz' in request.session:
        del request.session['quiz']
        request.session.modified = True
    
    # Redirect to result page
    messages.success(request, 'Quiz submitted successfully!')
    return redirect(f'/scoring/result/{score_record.id}/')


@login_required
def result_view(request, score_id):
    """
    Display quiz results
    
    Shows:
    - Total marks scored
    - Time taken to complete the quiz
    - Navigation buttons to dashboard and chapter list
    
    Validates: Requirements 10.1, 10.2
    """
    # Fetch score record by ID
    score = get_object_or_404(Score, id=score_id)
    
    # Verify the score belongs to the logged-in user
    user_id = request.session.get('user_id')
    if score.user.id != user_id:
        messages.error(request, 'You do not have permission to view this result.')
        return redirect('/quiz/chapters/')
    
    # Calculate time taken in minutes and seconds
    minutes = score.time_taken // 60
    seconds = score.time_taken % 60
    
    context = {
        'score': score,
        'minutes': minutes,
        'seconds': seconds,
    }
    
    return render(request, 'scoring/result.html', context)
