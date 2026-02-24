from django.test import TestCase, Client
from django.utils import timezone
from datetime import timedelta
from authentication.models import User
from quiz.models import Question
from scoring.models import Score


class TestQuizSubmissionAndTimeRecording(TestCase):
    """
    Unit tests for quiz submission and time recording
    Validates: Requirements 8.5, 9.4, 10.3
    """
    
    def setUp(self):
        """Set up test client, user, and test questions"""
        self.client = Client()
        self.user = User.objects.create(
            full_name='Test Student',
            email='student@test.com',
            role='student'
        )
        self.user.set_password('password123')
        self.user.save()
        
        # Create test questions
        self.questions = []
        for i in range(3):
            q = Question.objects.create(
                class_level=10,
                chapter='Linear Equations',
                concept='Test Concept',
                question_text=f'Test question {i+1}?',
                option1='Option A',
                option2='Option B',
                option3='Option C',
                option4='Option D',
                correct_option=1
            )
            self.questions.append(q)
    
    def test_submission_records_time_taken(self):
        """Test that quiz submission records time_taken in seconds"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Manually set start_time to 5 minutes ago
        session = self.client.session
        quiz_data = session['quiz']
        past_time = timezone.now() - timedelta(minutes=5)
        quiz_data['start_time'] = past_time.isoformat()
        
        # Add some answers
        quiz_data['answers'] = {
            str(self.questions[0].id): 1,
            str(self.questions[1].id): 2,
            str(self.questions[2].id): 1
        }
        session['quiz'] = quiz_data
        session.save()
        
        # Submit quiz
        response = self.client.post('/scoring/submit/Linear%20Equations/', {
            'submit_quiz': 'true'
        })
        
        # Should redirect to result page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/result/', response.url)
        
        # Verify score record was created with time_taken
        score = Score.objects.filter(user=self.user).first()
        self.assertIsNotNone(score)
        
        # time_taken should be around 300 seconds (5 minutes)
        self.assertGreater(score.time_taken, 290)
        self.assertLess(score.time_taken, 310)
    
    def test_submission_calculates_time_from_start_to_end(self):
        """Test that time_taken is calculated from start_time to submission time"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Manually set start_time to 10 seconds ago
        session = self.client.session
        quiz_data = session['quiz']
        past_time = timezone.now() - timedelta(seconds=10)
        quiz_data['start_time'] = past_time.isoformat()
        
        # Add some answers
        quiz_data['answers'] = {
            str(self.questions[0].id): 1
        }
        session['quiz'] = quiz_data
        session.save()
        
        # Submit quiz
        response = self.client.post('/scoring/submit/Linear%20Equations/', {
            'submit_quiz': 'true'
        })
        
        # Verify score record has time_taken
        score = Score.objects.filter(user=self.user).first()
        self.assertIsNotNone(score)
        
        # time_taken should be around 10 seconds
        self.assertGreater(score.time_taken, 8)
        self.assertLess(score.time_taken, 15)
    
    def test_submission_stores_time_taken_with_score(self):
        """Test that time_taken is stored in the same record as the score"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Set start_time
        session = self.client.session
        quiz_data = session['quiz']
        past_time = timezone.now() - timedelta(minutes=2)
        quiz_data['start_time'] = past_time.isoformat()
        
        # Add correct answers
        quiz_data['answers'] = {
            str(self.questions[0].id): 1,
            str(self.questions[1].id): 1,
            str(self.questions[2].id): 1
        }
        session['quiz'] = quiz_data
        session.save()
        
        # Submit quiz
        response = self.client.post('/scoring/submit/Linear%20Equations/', {
            'submit_quiz': 'true'
        })
        
        # Verify score record has both score and time_taken
        score = Score.objects.filter(user=self.user).first()
        self.assertIsNotNone(score)
        self.assertEqual(score.score, 3)  # All correct
        self.assertGreater(score.time_taken, 0)
        self.assertIsNotNone(score.chapter)
        self.assertEqual(score.chapter, 'Linear Equations')
    
    def test_manual_submit_stops_timer(self):
        """Test that manual submission stops the timer (by navigating away)"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Set start_time
        session = self.client.session
        quiz_data = session['quiz']
        quiz_data['answers'] = {str(self.questions[0].id): 1}
        session['quiz'] = quiz_data
        session.save()
        
        # Submit quiz
        response = self.client.post('/scoring/submit/Linear%20Equations/', {
            'submit_quiz': 'true'
        })
        
        # Should redirect away from quiz page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/result/', response.url)
        
        # Quiz session should be cleared
        session = self.client.session
        self.assertNotIn('quiz', session)
