"""
Tests for ranking system

This module contains unit tests for the ranking calculation logic
and ranking views.
"""
from django.test import TestCase, Client
from authentication.models import User
from scoring.models import Score
from ranking.utils import RankingCalculator


class RankingCalculatorTests(TestCase):
    """Test cases for RankingCalculator class"""
    
    def setUp(self):
        """Set up test data"""
        # Create test students in Class 10
        self.student1 = User.objects.create(
            full_name='Alice Johnson',
            email='alice@example.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        self.student2 = User.objects.create(
            full_name='Bob Smith',
            email='bob@example.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        self.student3 = User.objects.create(
            full_name='Charlie Brown',
            email='charlie@example.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        # Create test student in Class 9 (should not appear in Class 10 rankings)
        self.student4 = User.objects.create(
            full_name='David Lee',
            email='david@example.com',
            password='hashed_password',
            class_level=9,
            role='student'
        )
        
        # Create scores for students
        # Alice: 45 + 40 = 85 total
        Score.objects.create(user=self.student1, chapter='Linear Equations', score=45, time_taken=3600)
        Score.objects.create(user=self.student1, chapter='Quadratic Equations', score=40, time_taken=3500)
        
        # Bob: 50 + 48 = 98 total (highest)
        Score.objects.create(user=self.student2, chapter='Linear Equations', score=50, time_taken=3200)
        Score.objects.create(user=self.student2, chapter='Quadratic Equations', score=48, time_taken=3300)
        
        # Charlie: 30 total (lowest)
        Score.objects.create(user=self.student3, chapter='Linear Equations', score=30, time_taken=4000)
        
        # David (Class 9): 40 total
        Score.objects.create(user=self.student4, chapter='Linear Equations', score=40, time_taken=3600)
    
    def test_calculate_rankings_returns_correct_order(self):
        """Test that rankings are in descending order by total score"""
        rankings = RankingCalculator.calculate_rankings(10)
        
        # Should have 3 students from Class 10
        self.assertEqual(len(rankings), 3)
        
        # Check order: Bob (98), Alice (85), Charlie (30)
        self.assertEqual(rankings[0]['name'], 'Bob Smith')
        self.assertEqual(rankings[0]['total_score'], 98)
        
        self.assertEqual(rankings[1]['name'], 'Alice Johnson')
        self.assertEqual(rankings[1]['total_score'], 85)
        
        self.assertEqual(rankings[2]['name'], 'Charlie Brown')
        self.assertEqual(rankings[2]['total_score'], 30)
    
    def test_calculate_rankings_filters_by_class(self):
        """Test that rankings only include students from specified class"""
        rankings = RankingCalculator.calculate_rankings(10)
        
        # Should not include David from Class 9
        student_names = [r['name'] for r in rankings]
        self.assertNotIn('David Lee', student_names)
        
        # Check Class 9 rankings separately
        rankings_class9 = RankingCalculator.calculate_rankings(9)
        self.assertEqual(len(rankings_class9), 1)
        self.assertEqual(rankings_class9[0]['name'], 'David Lee')
    
    def test_calculate_rankings_with_no_scores(self):
        """Test ranking calculation for student with no quiz attempts"""
        # Create a new student with no scores
        new_student = User.objects.create(
            full_name='Eve Wilson',
            email='eve@example.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        rankings = RankingCalculator.calculate_rankings(10)
        
        # Should include Eve with 0 total score
        eve_ranking = next((r for r in rankings if r['name'] == 'Eve Wilson'), None)
        self.assertIsNotNone(eve_ranking)
        self.assertEqual(eve_ranking['total_score'], 0)
    
    def test_calculate_rankings_empty_class(self):
        """Test ranking calculation for class with no students"""
        rankings = RankingCalculator.calculate_rankings(5)
        
        # Should return empty list
        self.assertEqual(len(rankings), 0)


class RankingViewTests(TestCase):
    """Test cases for ranking view"""
    
    def setUp(self):
        """Set up test data"""
        self.client = Client()
        
        # Create test student
        self.student = User.objects.create(
            full_name='Test Student',
            email='test@example.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        # Create some scores
        Score.objects.create(user=self.student, chapter='Linear Equations', score=45, time_taken=3600)
    
    def test_ranking_view_requires_login(self):
        """Test that ranking view redirects to login if not authenticated"""
        response = self.client.get('/ranking/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_ranking_view_requires_class_selection(self):
        """Test that ranking view redirects to class selection if no class selected"""
        # Create session with user but no class
        session = self.client.session
        session['user_id'] = self.student.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/ranking/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('class-selection', response.url)
    
    def test_ranking_view_displays_leaderboard(self):
        """Test that ranking view displays leaderboard with correct data"""
        # Create session with user and class
        session = self.client.session
        session['user_id'] = self.student.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/ranking/')
        
        # Should return 200 OK
        self.assertEqual(response.status_code, 200)
        
        # Should use correct template
        self.assertTemplateUsed(response, 'ranking/ranking.html')
        
        # Should have rankings in context
        self.assertIn('rankings', response.context)
        self.assertIn('selected_class', response.context)
        self.assertEqual(response.context['selected_class'], 10)

