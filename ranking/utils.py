"""
Ranking calculation utilities

This module provides the RankingCalculator class for calculating
student rankings based on total quiz scores.

Validates: Requirements 13.1, 13.2
"""
from django.db.models import Sum
from authentication.models import User
from scoring.models import Score


class RankingCalculator:
    """
    Calculates student rankings based on total quiz scores
    
    The calculator sums all quiz scores for each student and ranks them
    in descending order by total score, filtered by class level.
    """
    
    @staticmethod
    def calculate_rankings(class_level):
        """
        Calculate rankings for a specific class
        
        Args:
            class_level: int (5-10) - The class level to filter students
        
        Returns:
            List of dicts with student info and total score, sorted by score descending
            Each dict contains:
                - user_id: int - Student's user ID
                - name: str - Student's full name
                - total_score: int - Sum of all quiz scores
        
        Validates: Requirements 13.1, 13.2
        """
        # Get all students in the specified class
        students = User.objects.filter(class_level=class_level, role='student')
        
        rankings = []
        for student in students:
            # Sum total score for each student across all quizzes
            total_score = Score.objects.filter(user_id=student.id).aggregate(
                Sum('score')
            )['score__sum'] or 0
            
            rankings.append({
                'user_id': student.id,
                'name': student.full_name,
                'total_score': total_score
            })
        
        # Sort students in descending order by total score
        rankings.sort(key=lambda x: x['total_score'], reverse=True)
        
        return rankings
