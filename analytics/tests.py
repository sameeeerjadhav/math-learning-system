from django.test import TestCase, Client
from django.urls import reverse
from authentication.models import User
from scoring.models import Score
from datetime import datetime


class DashboardViewTests(TestCase):
    """
    Test cases for analytics dashboard view
    
    Validates: Requirements 12.1, 12.2, 12.3, 12.4, 12.5
    """
    
    def setUp(self):
        """Set up test client and test user"""
        self.client = Client()
        
        # Create test user
        self.user = User.objects.create(
            full_name='Test Student',
            email='student@test.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        # Create test scores
        Score.objects.create(
            user=self.user,
            chapter='Linear Equations',
            score=35,
            time_taken=3600
        )
        Score.objects.create(
            user=self.user,
            chapter='Quadratic Equations',
            score=42,
            time_taken=3200
        )
        Score.objects.create(
            user=self.user,
            chapter='Linear Equations',
            score=40,
            time_taken=3400
        )
    
    def test_dashboard_requires_login(self):
        """Test that dashboard redirects to login if not authenticated"""
        response = self.client.get('/analytics/dashboard/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_dashboard_displays_statistics(self):
        """Test that dashboard displays correct statistics"""
        # Log in the user
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/analytics/dashboard/')
        self.assertEqual(response.status_code, 200)
        
        # Check total attempts
        self.assertContains(response, '3')  # Total attempts
        
        # Check average score (35 + 42 + 40) / 3 = 39
        self.assertContains(response, '39')
        
        # Check chapter names appear
        self.assertContains(response, 'Linear Equations')
        self.assertContains(response, 'Quadratic Equations')
    
    def test_dashboard_with_no_attempts(self):
        """Test dashboard displays message when no quizzes attempted"""
        # Create user with no scores
        new_user = User.objects.create(
            full_name='New Student',
            email='new@test.com',
            password='hashed_password',
            class_level=10,
            role='student'
        )
        
        # Log in the new user
        session = self.client.session
        session['user_id'] = new_user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/analytics/dashboard/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "You haven't attempted any quizzes yet")
    
    def test_chart_data_preparation(self):
        """Test that chart data is properly formatted"""
        # Log in the user
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/analytics/dashboard/')
        self.assertEqual(response.status_code, 200)
        
        # Check that Chart.js script is included
        self.assertContains(response, 'chart.js')
        self.assertContains(response, 'barChart')
        self.assertContains(response, 'pieChart')
