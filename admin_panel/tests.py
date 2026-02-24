"""
Tests for admin panel question management
"""
from django.test import TestCase, Client
from django.urls import reverse
from authentication.models import User
from quiz.models import Question, Chapter


class QuestionCreateViewTest(TestCase):
    """
    Tests for QuestionCreateView
    
    Requirements: 15.1, 15.2, 15.3
    """
    
    def setUp(self):
        """Set up test client and admin user"""
        self.client = Client()
        
        # Create admin user
        self.admin = User.objects.create(
            full_name='Admin User',
            email='admin@test.com',
            role='admin'
        )
        self.admin.set_password('admin123')
        self.admin.save()
        
        # Create student user for access control tests
        self.student = User.objects.create(
            full_name='Student User',
            email='student@test.com',
            role='student',
            class_level=10
        )
        self.student.set_password('student123')
        self.student.save()
        
        # Create test chapter
        self.chapter = Chapter.objects.create(
            name='Linear Equations',
            class_level=10,
            subject='Algebra',
            description='Test chapter for linear equations'
        )
    
    def test_get_question_form_as_admin(self):
        """
        Test that admin can access question creation form
        
        Requirements: 15.1
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/create/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create Question')
        self.assertContains(response, 'class_level')
        self.assertContains(response, 'chapter')
        self.assertContains(response, 'concept')
        self.assertContains(response, 'question_text')
        self.assertContains(response, 'option1')
        self.assertContains(response, 'option2')
        self.assertContains(response, 'option3')
        self.assertContains(response, 'option4')
        self.assertContains(response, 'correct_option')
    
    def test_create_question_with_valid_data(self):
        """
        Test that valid question data creates a question successfully
        
        Requirements: 15.2, 15.3
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit valid question data
        response = self.client.post('/admin-panel/questions/create/', {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Solving linear equations in one variable',
            'question_text': 'Solve for x: 2x + 5 = 15',
            'option1': 'x = 5',
            'option2': 'x = 10',
            'option3': 'x = 7.5',
            'option4': 'x = 2.5',
            'correct_option': 1
        })
        
        # Should redirect after successful creation
        self.assertEqual(response.status_code, 302)
        
        # Verify question was created in database
        question = Question.objects.get(question_text='Solve for x: 2x + 5 = 15')
        self.assertEqual(question.class_level, 10)
        self.assertEqual(question.chapter, 'Linear Equations')
        self.assertEqual(question.concept, 'Solving linear equations in one variable')
        self.assertEqual(question.option1, 'x = 5')
        self.assertEqual(question.option2, 'x = 10')
        self.assertEqual(question.option3, 'x = 7.5')
        self.assertEqual(question.option4, 'x = 2.5')
        self.assertEqual(question.correct_option, 1)
    
    def test_create_question_with_missing_fields(self):
        """
        Test that missing required fields are rejected with error message
        
        Requirements: 15.2
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit incomplete data (missing chapter)
        response = self.client.post('/admin-panel/questions/create/', {
            'class_level': 10,
            'chapter': '',  # Missing
            'concept': 'Test concept',
            'question_text': 'Test question?',
            'option1': 'A',
            'option2': 'B',
            'option3': 'C',
            'option4': 'D',
            'correct_option': 1
        })
        
        # Should stay on form page with errors
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')
        
        # Verify no question was created
        self.assertEqual(Question.objects.count(), 0)
    
    def test_create_question_with_invalid_correct_option(self):
        """
        Test that correct_option outside 1-4 range is rejected
        
        Requirements: 15.2
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit data with invalid correct_option
        response = self.client.post('/admin-panel/questions/create/', {
            'class_level': 10,
            'chapter': 'Test Chapter',
            'concept': 'Test concept',
            'question_text': 'Test question?',
            'option1': 'A',
            'option2': 'B',
            'option3': 'C',
            'option4': 'D',
            'correct_option': 5  # Invalid - should be 1-4
        })
        
        # Should stay on form page with errors
        self.assertEqual(response.status_code, 200)
        
        # Verify no question was created
        self.assertEqual(Question.objects.count(), 0)
    
    def test_student_cannot_access_question_creation(self):
        """
        Test that students cannot access question creation form
        
        Requirements: 14.1, 14.3
        """
        # Login as student
        session = self.client.session
        session['user_id'] = self.student.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/admin-panel/questions/create/')
        
        # Should redirect to login with error
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_unauthenticated_cannot_access_question_creation(self):
        """
        Test that unauthenticated users cannot access question creation
        
        Requirements: 3.3, 3.4, 17.2
        """
        response = self.client.get('/admin-panel/questions/create/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_success_message_displayed_after_creation(self):
        """
        Test that success message is displayed after question creation
        
        Requirements: 15.3
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit valid question data
        response = self.client.post('/admin-panel/questions/create/', {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Solving linear equations',
            'question_text': 'What is 2 + 2?',
            'option1': '3',
            'option2': '4',
            'option3': '5',
            'option4': '6',
            'correct_option': 2
        }, follow=True)
        
        # Check for success message
        messages = list(response.context['messages'])
        self.assertEqual(len(messages), 1)
        self.assertIn('created successfully', str(messages[0]))



class QuestionListViewTest(TestCase):
    """
    Tests for QuestionListView
    
    Requirements: 15.4
    """
    
    def setUp(self):
        """Set up test client, admin user, and test questions"""
        self.client = Client()
        
        # Create admin user
        self.admin = User.objects.create(
            full_name='Admin User',
            email='admin@test.com',
            role='admin'
        )
        self.admin.set_password('admin123')
        self.admin.save()
        
        # Create test chapters
        self.chapter1 = Chapter.objects.create(
            name='Linear Equations',
            class_level=10,
            subject='Algebra',
            description='Test chapter'
        )
        
        self.chapter2 = Chapter.objects.create(
            name='Geometry',
            class_level=9,
            subject='Geometry',
            description='Test chapter'
        )
        
        # Create test questions
        self.question1 = Question.objects.create(
            class_level=10,
            chapter='Linear Equations',
            concept='Solving equations',
            question_text='What is x if 2x = 10?',
            option1='x = 5',
            option2='x = 10',
            option3='x = 2',
            option4='x = 20',
            correct_option=1
        )
        
        self.question2 = Question.objects.create(
            class_level=9,
            chapter='Geometry',
            concept='Triangles',
            question_text='What is the sum of angles in a triangle?',
            option1='90 degrees',
            option2='180 degrees',
            option3='270 degrees',
            option4='360 degrees',
            correct_option=2
        )
    
    def test_list_displays_all_questions(self):
        """
        Test that question list displays all questions
        
        Requirements: 15.4
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'What is x if 2x = 10?')
        self.assertContains(response, 'What is the sum of angles in a triangle?')
        self.assertContains(response, 'Linear Equations')
        self.assertContains(response, 'Geometry')
    
    def test_list_shows_edit_delete_buttons(self):
        """
        Test that edit and delete buttons are displayed for each question
        
        Requirements: 15.4
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, f'/admin-panel/questions/{self.question1.id}/edit/')
        self.assertContains(response, f'/admin-panel/questions/{self.question1.id}/delete/')
        self.assertContains(response, f'/admin-panel/questions/{self.question2.id}/edit/')
        self.assertContains(response, f'/admin-panel/questions/{self.question2.id}/delete/')
    
    def test_empty_list_shows_message(self):
        """
        Test that empty list shows appropriate message
        
        Requirements: 15.4
        """
        # Delete all questions
        Question.objects.all().delete()
        
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No questions found')
    
    def test_unauthenticated_cannot_access_list(self):
        """
        Test that unauthenticated users cannot access question list
        
        Requirements: 3.3, 3.4, 17.2
        """
        response = self.client.get('/admin-panel/questions/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)


class QuestionUpdateViewTest(TestCase):
    """
    Tests for QuestionUpdateView
    
    Requirements: 15.4, 15.5
    """
    
    def setUp(self):
        """Set up test client, admin user, and test question"""
        self.client = Client()
        
        # Create admin user
        self.admin = User.objects.create(
            full_name='Admin User',
            email='admin@test.com',
            role='admin'
        )
        self.admin.set_password('admin123')
        self.admin.save()
        
        # Create test chapters
        self.chapter = Chapter.objects.create(
            name='Linear Equations',
            class_level=10,
            subject='Algebra',
            description='Test chapter'
        )
        
        self.chapter2 = Chapter.objects.create(
            name='Quadratic Equations',
            class_level=9,
            subject='Algebra',
            description='Test chapter'
        )
        
        # Create test question
        self.question = Question.objects.create(
            class_level=10,
            chapter='Linear Equations',
            concept='Solving equations',
            question_text='What is x if 2x = 10?',
            option1='x = 5',
            option2='x = 10',
            option3='x = 2',
            option4='x = 20',
            correct_option=1
        )
    
    def test_get_edit_form_with_prefilled_data(self):
        """
        Test that edit form displays with pre-filled question data
        
        Requirements: 15.4
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get(f'/admin-panel/questions/{self.question.id}/edit/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Edit Question')
        self.assertContains(response, 'What is x if 2x = 10?')
        self.assertContains(response, 'Linear Equations')
        self.assertContains(response, 'x = 5')
    
    def test_update_question_with_valid_data(self):
        """
        Test that valid data updates question successfully
        
        Requirements: 15.5
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit updated data
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/edit/', {
            'class_level': 9,  # Changed from 10
            'chapter': 'Quadratic Equations',  # Changed
            'concept': 'Solving quadratic equations',  # Changed
            'question_text': 'What is x if x^2 = 25?',  # Changed
            'option1': 'x = 5',
            'option2': 'x = -5',
            'option3': 'x = ±5',  # Changed
            'option4': 'x = 25',
            'correct_option': 3  # Changed
        })
        
        # Should redirect after successful update
        self.assertEqual(response.status_code, 302)
        
        # Verify question was updated in database
        updated_question = Question.objects.get(id=self.question.id)
        self.assertEqual(updated_question.class_level, 9)
        self.assertEqual(updated_question.chapter, 'Quadratic Equations')
        self.assertEqual(updated_question.concept, 'Solving quadratic equations')
        self.assertEqual(updated_question.question_text, 'What is x if x^2 = 25?')
        self.assertEqual(updated_question.option3, 'x = ±5')
        self.assertEqual(updated_question.correct_option, 3)
    
    def test_update_with_invalid_data_shows_errors(self):
        """
        Test that invalid data shows validation errors
        
        Requirements: 15.5
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit invalid data (missing chapter)
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/edit/', {
            'class_level': 10,
            'chapter': '',  # Missing
            'concept': 'Test',
            'question_text': 'Test?',
            'option1': 'A',
            'option2': 'B',
            'option3': 'C',
            'option4': 'D',
            'correct_option': 1
        })
        
        # Should stay on form page with errors
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'This field is required')
        
        # Verify question was not updated
        unchanged_question = Question.objects.get(id=self.question.id)
        self.assertEqual(unchanged_question.chapter, 'Linear Equations')
    
    def test_update_nonexistent_question_returns_404(self):
        """
        Test that updating non-existent question returns 404
        
        Requirements: 15.4
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/99999/edit/')
        
        self.assertEqual(response.status_code, 404)
    
    def test_success_message_displayed_after_update(self):
        """
        Test that success message is displayed after question update
        
        Requirements: 15.5
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit updated data (using existing chapter)
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/edit/', {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Updated concept',
            'question_text': 'Updated question?',
            'option1': 'A',
            'option2': 'B',
            'option3': 'C',
            'option4': 'D',
            'correct_option': 1
        }, follow=True)
        
        # Check for success message
        messages = list(response.context['messages'])
        self.assertEqual(len(messages), 1)
        self.assertIn('updated successfully', str(messages[0]))


class QuestionDeleteViewTest(TestCase):
    """
    Tests for QuestionDeleteView
    
    Requirements: 15.6, 15.7
    """
    
    def setUp(self):
        """Set up test client, admin user, and test question"""
        self.client = Client()
        
        # Create admin user
        self.admin = User.objects.create(
            full_name='Admin User',
            email='admin@test.com',
            role='admin'
        )
        self.admin.set_password('admin123')
        self.admin.save()
        
        # Create test chapter
        self.chapter = Chapter.objects.create(
            name='Linear Equations',
            class_level=10,
            subject='Algebra',
            description='Test chapter'
        )
        
        # Create test question
        self.question = Question.objects.create(
            class_level=10,
            chapter='Linear Equations',
            concept='Solving equations',
            question_text='What is x if 2x = 10?',
            option1='x = 5',
            option2='x = 10',
            option3='x = 2',
            option4='x = 20',
            correct_option=1
        )
    
    def test_get_delete_confirmation_page(self):
        """
        Test that delete confirmation page displays question details
        
        Requirements: 15.6
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get(f'/admin-panel/questions/{self.question.id}/delete/')
        
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Delete Question')
        self.assertContains(response, 'Are you sure')
        self.assertContains(response, 'What is x if 2x = 10?')
        self.assertContains(response, 'Linear Equations')
    
    def test_delete_question_removes_from_database(self):
        """
        Test that POST request deletes question from database
        
        Requirements: 15.7
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Verify question exists
        self.assertEqual(Question.objects.filter(id=self.question.id).count(), 1)
        
        # Submit delete request
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/delete/')
        
        # Should redirect after deletion
        self.assertEqual(response.status_code, 302)
        
        # Verify question was deleted
        self.assertEqual(Question.objects.filter(id=self.question.id).count(), 0)
    
    def test_delete_nonexistent_question_returns_404(self):
        """
        Test that deleting non-existent question returns 404
        
        Requirements: 15.7
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        response = self.client.get('/admin-panel/questions/99999/delete/')
        
        self.assertEqual(response.status_code, 404)
    
    def test_success_message_displayed_after_deletion(self):
        """
        Test that success message is displayed after question deletion
        
        Requirements: 15.7
        """
        # Login as admin
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Submit delete request
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/delete/', follow=True)
        
        # Check for success message
        messages = list(response.context['messages'])
        self.assertEqual(len(messages), 1)
        self.assertIn('deleted successfully', str(messages[0]))
    
    def test_unauthenticated_cannot_delete_question(self):
        """
        Test that unauthenticated users cannot delete questions
        
        Requirements: 3.3, 3.4, 17.2
        """
        response = self.client.post(f'/admin-panel/questions/{self.question.id}/delete/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
        
        # Verify question was not deleted
        self.assertEqual(Question.objects.filter(id=self.question.id).count(), 1)
