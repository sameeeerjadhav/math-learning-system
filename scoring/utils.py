"""
Score calculation utilities

This module provides the ScoreCalculator class for calculating quiz scores
based on correct answers.

Validates: Requirements 9.1, 9.2, 9.3
"""
from quiz.models import Question


class ScoreCalculator:
    """
    Calculates quiz scores based on correct answers
    
    Scoring rules:
    - 1 mark for each correct answer (selected option == correct_option)
    - 0 marks for incorrect or unanswered questions
    - Total score is the sum of correct answers
    """
    
    @staticmethod
    def calculate_score(question_ids, answers):
        """
        Calculate total score for a quiz
        
        Args:
            question_ids: List of question IDs in the quiz
            answers: Dict mapping question_id (as string) to selected option (int)
        
        Returns:
            total_score: int (1 mark per correct answer)
        
        Example:
            question_ids = [1, 2, 3]
            answers = {'1': 2, '2': 1}  # Question 3 unanswered
            score = ScoreCalculator.calculate_score(question_ids, answers)
        """
        score = 0
        
        # Fetch all questions for the quiz
        questions = Question.objects.filter(id__in=question_ids)
        
        # Calculate score by comparing selected option with correct option
        for question in questions:
            # Get selected option for this question (answers dict uses string keys)
            selected = answers.get(str(question.id))
            
            # Award 1 mark if selected option matches correct option
            if selected is not None and selected == question.correct_option:
                score += 1
            # Otherwise award 0 marks (incorrect or unanswered)
        
        return score
