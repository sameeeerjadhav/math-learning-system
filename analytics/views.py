from django.shortcuts import render
from django.views import View
from django.db.models import Avg, Count, Sum
from authentication.views import login_required, admin_required
from authentication.models import User
from scoring.models import Score
from quiz.models import Question, Chapter
import json


@login_required
def dashboard_view(request):
    """
    Display progress analytics dashboard for logged-in student
    
    Shows:
    - Total quizzes attempted
    - Average score across all quizzes
    - Chapter-wise performance
    - Bar chart (attempts vs scores)
    - Pie chart (correct vs incorrect ratio)
    
    Validates: Requirements 12.1, 12.2, 12.3, 12.4, 12.5
    """
    user_id = request.session['user_id']
    role = request.session.get('role')
    
    # If admin, redirect to admin analytics
    if role == 'admin':
        return admin_analytics_view(request)
    
    # Fetch all scores for the logged-in user
    scores = Score.objects.filter(user_id=user_id).order_by('-date')
    
    # Calculate total quizzes attempted
    total_attempts = scores.count()
    
    # Calculate average score
    avg_score = scores.aggregate(Avg('score'))['score__avg'] or 0
    
    # Group scores by chapter for chapter-wise performance
    chapter_performance = {}
    for score in scores:
        if score.chapter not in chapter_performance:
            chapter_performance[score.chapter] = {
                'attempts': 0,
                'total_score': 0,
                'scores': []
            }
        chapter_performance[score.chapter]['attempts'] += 1
        chapter_performance[score.chapter]['total_score'] += score.score
        chapter_performance[score.chapter]['scores'].append(score.score)
    
    # Calculate average for each chapter
    for chapter, data in chapter_performance.items():
        data['average'] = data['total_score'] / data['attempts'] if data['attempts'] > 0 else 0
    
    # Prepare bar chart data (attempts vs scores per chapter)
    bar_chart_data = prepare_bar_chart_data(chapter_performance)
    
    # Prepare pie chart data (correct vs incorrect ratio)
    pie_chart_data = prepare_pie_chart_data(scores)
    
    context = {
        'total_attempts': total_attempts,
        'average_score': round(avg_score, 2),
        'chapter_performance': chapter_performance,
        'bar_chart_data': json.dumps(bar_chart_data),
        'pie_chart_data': json.dumps(pie_chart_data),
        'recent_scores': scores[:5]  # Show 5 most recent attempts
    }
    
    return render(request, 'analytics/dashboard.html', context)


@admin_required
def admin_analytics_view(request):
    """
    Display admin analytics dashboard showing all students' performance
    
    Shows:
    - Total students
    - Total quizzes attempted
    - Average score across all students
    - Student-wise performance table
    - Chapter-wise performance chart
    - Top performers
    - Recent quiz attempts
    
    Admin only view
    """
    # Get all students
    students = User.objects.filter(role='student')
    total_students = students.count()
    
    # Get all scores
    all_scores = Score.objects.all().order_by('-date')
    total_attempts = all_scores.count()
    
    # Calculate overall average score
    avg_score = all_scores.aggregate(Avg('score'))['score__avg'] or 0
    
    # Get student-wise performance
    student_performance = []
    for student in students:
        student_scores = Score.objects.filter(user=student)
        if student_scores.exists():
            student_avg = student_scores.aggregate(Avg('score'))['score__avg']
            student_total = student_scores.aggregate(Sum('score'))['score__sum']
            student_performance.append({
                'name': student.full_name,
                'email': student.email,
                'class_level': student.class_level,
                'attempts': student_scores.count(),
                'total_score': student_total,
                'average_score': round(student_avg, 2)
            })
    
    # Sort by average score descending
    student_performance.sort(key=lambda x: x['average_score'], reverse=True)
    
    # Get chapter-wise performance (all students)
    chapter_performance = {}
    for score in all_scores:
        if score.chapter not in chapter_performance:
            chapter_performance[score.chapter] = {
                'attempts': 0,
                'total_score': 0,
                'scores': []
            }
        chapter_performance[score.chapter]['attempts'] += 1
        chapter_performance[score.chapter]['total_score'] += score.score
        chapter_performance[score.chapter]['scores'].append(score.score)
    
    # Calculate average for each chapter
    for chapter, data in chapter_performance.items():
        data['average'] = data['total_score'] / data['attempts'] if data['attempts'] > 0 else 0
    
    # Prepare chart data
    bar_chart_data = prepare_admin_bar_chart_data(chapter_performance)
    
    # Get top 5 performers
    top_performers = student_performance[:5]
    
    # Get recent attempts (last 10)
    recent_attempts = []
    for score in all_scores[:10]:
        recent_attempts.append({
            'student_name': score.user.full_name,
            'chapter': score.chapter,
            'score': score.score,
            'time_taken': score.time_taken,
            'date': score.date
        })
    
    # Get system statistics
    total_chapters = Chapter.objects.count()
    total_questions = Question.objects.count()
    
    context = {
        'is_admin': True,
        'total_students': total_students,
        'total_attempts': total_attempts,
        'average_score': round(avg_score, 2),
        'total_chapters': total_chapters,
        'total_questions': total_questions,
        'student_performance': student_performance,
        'chapter_performance': chapter_performance,
        'bar_chart_data': json.dumps(bar_chart_data),
        'top_performers': top_performers,
        'recent_attempts': recent_attempts,
    }
    
    return render(request, 'analytics/admin_dashboard.html', context)


def prepare_bar_chart_data(chapter_performance):
    """
    Prepare data for bar chart showing attempts vs scores per chapter
    
    Args:
        chapter_performance: Dict with chapter-wise statistics
    
    Returns:
        Dict with labels and datasets for Chart.js
    
    Validates: Requirements 12.4
    """
    labels = list(chapter_performance.keys())
    attempts_data = [data['attempts'] for data in chapter_performance.values()]
    avg_scores_data = [round(data['average'], 2) for data in chapter_performance.values()]
    
    return {
        'labels': labels,
        'datasets': [
            {
                'label': 'Attempts',
                'data': attempts_data,
                'backgroundColor': 'rgba(54, 162, 235, 0.6)',
                'borderColor': 'rgba(54, 162, 235, 1)',
                'borderWidth': 1
            },
            {
                'label': 'Average Score',
                'data': avg_scores_data,
                'backgroundColor': 'rgba(75, 192, 192, 0.6)',
                'borderColor': 'rgba(75, 192, 192, 1)',
                'borderWidth': 1
            }
        ]
    }


def prepare_pie_chart_data(scores):
    """
    Prepare data for pie chart showing correct vs incorrect answers ratio
    
    Assumes each quiz has 50 questions (50 marks total)
    
    Args:
        scores: QuerySet of Score objects
    
    Returns:
        Dict with labels and data for Chart.js
    
    Validates: Requirements 12.5
    """
    total_correct = sum(score.score for score in scores)
    total_questions = scores.count() * 50  # Assuming 50 questions per quiz
    total_incorrect = total_questions - total_correct
    
    return {
        'labels': ['Correct', 'Incorrect'],
        'datasets': [{
            'data': [total_correct, total_incorrect],
            'backgroundColor': [
                'rgba(75, 192, 192, 0.6)',
                'rgba(255, 99, 132, 0.6)'
            ],
            'borderColor': [
                'rgba(75, 192, 192, 1)',
                'rgba(255, 99, 132, 1)'
            ],
            'borderWidth': 1
        }]
    }



def prepare_admin_bar_chart_data(chapter_performance):
    """
    Prepare data for admin bar chart showing chapter-wise performance
    
    Args:
        chapter_performance: Dict with chapter-wise statistics
    
    Returns:
        Dict with labels and datasets for Chart.js
    """
    labels = list(chapter_performance.keys())
    attempts_data = [data['attempts'] for data in chapter_performance.values()]
    avg_scores_data = [round(data['average'], 2) for data in chapter_performance.values()]
    
    return {
        'labels': labels,
        'datasets': [
            {
                'label': 'Total Attempts',
                'data': attempts_data,
                'backgroundColor': 'rgba(102, 126, 234, 0.6)',
                'borderColor': 'rgba(102, 126, 234, 1)',
                'borderWidth': 2
            },
            {
                'label': 'Average Score',
                'data': avg_scores_data,
                'backgroundColor': 'rgba(118, 75, 162, 0.6)',
                'borderColor': 'rgba(118, 75, 162, 1)',
                'borderWidth': 2
            }
        ]
    }
