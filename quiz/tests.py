from django.test import TestCase, Client
from authentication.models import User


class TestClassSelection(TestCase):
    """
    Unit tests for class selection functionality
    Validates: Requirements 4.1, 4.2, 4.3, 3.2
    """
    
    def setUp(self):
        """Set up test client and user"""
        self.client = Client()
        self.user = User.objects.create(
            full_name='Test Student',
            email='student@test.com',
            role='student'
        )
        self.user.set_password('password123')
        self.user.save()
    
    def test_class_selection_requires_login(self):
        """Test that class selection page requires authentication"""
        response = self.client.get('/quiz/class-selection/')
        
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_class_selection_displays_classes_5_to_10(self):
        """Test that class selection page displays classes 5-10"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Access class selection page
        response = self.client.get('/quiz/class-selection/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify all classes 5-10 are displayed
        for class_num in range(5, 11):
            self.assertIn(f'Class {class_num}', content)
    
    def test_class_selection_stores_in_session(self):
        """Test that selecting a class stores it in session"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Select class 8
        response = self.client.post('/quiz/class-selection/', {
            'class_level': '8'
        })
        
        # Should redirect to chapter list
        self.assertEqual(response.status_code, 302)
        self.assertIn('/chapters/', response.url)
        
        # Verify class is stored in session
        session = self.client.session
        self.assertEqual(session.get('selected_class'), 8)
    
    def test_class_selection_validates_range(self):
        """Test that class selection validates the range (5-10)"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Try to select invalid class (out of range)
        response = self.client.post('/quiz/class-selection/', {
            'class_level': '15'
        })
        
        # Should stay on same page with error
        self.assertEqual(response.status_code, 200)
        
        # Verify class is NOT stored in session
        session = self.client.session
        self.assertNotEqual(session.get('selected_class'), 15)
    
    def test_class_selection_requires_selection(self):
        """Test that submitting without selection shows error"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Submit without selecting a class
        response = self.client.post('/quiz/class-selection/', {})
        
        # Should stay on same page
        self.assertEqual(response.status_code, 200)
    
    def test_class_selection_redirects_to_chapters(self):
        """Test that successful class selection redirects to chapter list"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Select class 10
        response = self.client.post('/quiz/class-selection/', {
            'class_level': '10'
        })
        
        # Should redirect to chapter list
        self.assertEqual(response.status_code, 302)
        self.assertIn('/chapters/', response.url)
    
    def test_all_classes_5_to_10_can_be_selected(self):
        """Test that each class from 5-10 can be successfully selected"""
        # Login
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Test each class
        for class_num in range(5, 11):
            response = self.client.post('/quiz/class-selection/', {
                'class_level': str(class_num)
            })
            
            # Should redirect
            self.assertEqual(response.status_code, 302)
            
            # Verify class is stored in session
            session = self.client.session
            self.assertEqual(session.get('selected_class'), class_num)



class TestChapterList(TestCase):
    """
    Unit tests for chapter list functionality
    Validates: Requirements 5.1, 5.2
    """
    
    def setUp(self):
        """Set up test client and user"""
        from quiz.models import Chapter
        
        self.client = Client()
        self.user = User.objects.create(
            full_name='Test Student',
            email='student@test.com',
            role='student'
        )
        self.user.set_password('password123')
        self.user.save()
        
        Chapter.objects.create(name='Linear Equations', class_level=10, subject='Algebra')
        Chapter.objects.create(name='Quadratic Equations', class_level=10, subject='Algebra')
        Chapter.objects.create(name='Arithmetic Progression', class_level=10, subject='Algebra')
        Chapter.objects.create(name='Geometry Theme', class_level=10, subject='Geometry')
        Chapter.objects.create(name='Trigonometry Basics', class_level=10, subject='Trigonometry')
        Chapter.objects.create(name='Probability Concepts', class_level=10, subject='Probability')

    
    def test_chapter_list_requires_login(self):
        """Test that chapter list page requires authentication"""
        response = self.client.get('/quiz/chapters/')
        
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_chapter_list_requires_class_selection(self):
        """Test that chapter list requires a class to be selected"""
        # Login without selecting a class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/quiz/chapters/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('/class-selection/', response.url)
    
    def test_chapter_list_displays_subjects(self):
        """Test that chapter list displays all subject areas"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/chapters/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify all subjects are displayed
        self.assertIn('Algebra', content)
        self.assertIn('Geometry', content)
        self.assertIn('Trigonometry', content)
        self.assertIn('Probability', content)
    
    def test_chapter_list_displays_algebra_chapters(self):
        """Test that chapter list displays Algebra chapters"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/chapters/')
        content = response.content.decode()
        
        # Verify Algebra chapters
        self.assertIn('Linear Equations', content)
        self.assertIn('Quadratic Equations', content)
        self.assertIn('Arithmetic Progression', content)
    
    def test_chapter_list_organizes_by_subject(self):
        """Test that chapters are organized by subject area"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/chapters/')
        
        self.assertEqual(response.status_code, 200)
        self.assertIn('chapter_structure', response.context)
        
        # Verify structure has all subjects
        chapter_structure = response.context['chapter_structure']
        self.assertIn('Algebra', chapter_structure)
        self.assertIn('Geometry', chapter_structure)
        self.assertIn('Trigonometry', chapter_structure)
        self.assertIn('Probability', chapter_structure)


class TestConceptPage(TestCase):
    """
    Unit tests for concept page functionality
    Validates: Requirements 6.1, 6.2, 6.3, 6.4, 5.3
    """
    
    def setUp(self):
        """Set up test client and user"""
        from quiz.models import Chapter
        
        self.client = Client()
        self.user = User.objects.create(
            full_name='Test Student',
            email='student@test.com',
            role='student'
        )
        self.user.set_password('password123')
        self.user.save()
        
        Chapter.objects.create(name='Linear Equations', class_level=10, subject='Algebra')
        Chapter.objects.create(name='Quadratic Equations', class_level=10, subject='Algebra')

    
    def test_concept_page_requires_login(self):
        """Test that concept page requires authentication"""
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_concept_page_requires_class_selection(self):
        """Test that concept page requires a class to be selected"""
        # Login without selecting a class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('/class-selection/', response.url)
    
    def test_concept_page_displays_definition(self):
        """Test that concept page displays chapter definition"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify definition is displayed
        self.assertIn('Definition', content)
        self.assertIn('definition', response.context)
    
    def test_concept_page_displays_standard_forms(self):
        """Test that concept page displays standard forms"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify standard forms section is displayed
        self.assertIn('Standard Forms', content)
        self.assertIn('standard_forms', response.context)
        self.assertIsInstance(response.context['standard_forms'], list)
    
    def test_concept_page_displays_methods(self):
        """Test that concept page displays methods"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify methods section is displayed
        self.assertIn('Methods', content)
        self.assertIn('methods', response.context)
        self.assertIsInstance(response.context['methods'], list)
    
    def test_concept_page_has_start_quiz_button(self):
        """Test that concept page has Start Quiz button"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify Start Quiz button is present
        self.assertIn('Start Quiz', content)
    
    def test_concept_page_handles_invalid_chapter(self):
        """Test that concept page handles invalid chapter gracefully"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Invalid%20Chapter/')
        
        # Should redirect to chapter list
        self.assertEqual(response.status_code, 302)
        self.assertIn('/chapters/', response.url)
    
    def test_concept_page_displays_all_chapter_data(self):
        """Test that concept page displays complete chapter information"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/concept/Quadratic%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        
        # Verify all required context data is present
        self.assertIn('chapter', response.context)
        self.assertIn('definition', response.context)
        self.assertIn('standard_forms', response.context)
        self.assertIn('methods', response.context)
        self.assertEqual(response.context['chapter'], 'Quadratic Equations')



class TestQuizInitialization(TestCase):
    """
    Unit tests for quiz initialization and session management
    Validates: Requirements 11.1, 11.2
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
        
        # Import Question and Chapter models
        from quiz.models import Question, Chapter
        
        Chapter.objects.create(name='Linear Equations', class_level=10, subject='Algebra')
        
        # Create test questions
        for i in range(5):
            Question.objects.create(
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
    
    def test_quiz_requires_login(self):
        """Test that quiz page requires authentication"""
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_quiz_requires_class_selection(self):
        """Test that quiz requires a class to be selected"""
        # Login without selecting a class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('/class-selection/', response.url)
    
    def test_quiz_initializes_session_on_first_access(self):
        """Test that quiz initializes session data on first access"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        
        # Verify quiz session data is initialized
        session = self.client.session
        self.assertIn('quiz', session)
        quiz_data = session['quiz']
        
        self.assertEqual(quiz_data['chapter'], 'Linear Equations')
        self.assertIn('question_ids', quiz_data)
        self.assertIn('answers', quiz_data)
        self.assertIn('start_time', quiz_data)
        self.assertIn('current_index', quiz_data)
        self.assertEqual(quiz_data['current_index'], 0)
    
    def test_quiz_fetches_questions_for_class_and_chapter(self):
        """Test that quiz fetches questions for selected class and chapter"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        
        # Verify questions are fetched
        session = self.client.session
        quiz_data = session['quiz']
        self.assertEqual(len(quiz_data['question_ids']), 5)
    
    def test_quiz_displays_first_question(self):
        """Test that quiz displays the first question on initial load"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        content = response.content.decode()
        
        # Verify first question is displayed
        self.assertIn('Test question 1?', content)
        self.assertIn('Option A', content)
        self.assertIn('Option B', content)
        self.assertIn('Option C', content)
        self.assertIn('Option D', content)
    
    def test_quiz_handles_no_questions_gracefully(self):
        """Test that quiz handles chapters with no questions"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Try to access quiz for chapter with no questions
        response = self.client.get('/quiz/Quadratic%20Equations/')
        
        # Should redirect to chapter list with error message
        self.assertEqual(response.status_code, 302)
        self.assertIn('/chapters/', response.url)


class TestQuizNavigation(TestCase):
    """
    Unit tests for quiz question navigation
    Validates: Requirements 7.1, 7.2, 7.3, 7.4, 7.5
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
        
        # Import Question and Chapter models
        from quiz.models import Question, Chapter
        
        Chapter.objects.create(name='Linear Equations', class_level=10, subject='Algebra')
        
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
    
    def test_quiz_saves_answer_on_post(self):
        """Test that quiz saves selected answer to session"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Submit answer for first question
        response = self.client.post('/quiz/Linear%20Equations/', {
            'selected_option': '2'
        })
        
        # Verify answer is saved in session
        session = self.client.session
        quiz_data = session['quiz']
        question_id = str(self.questions[0].id)
        self.assertEqual(quiz_data['answers'].get(question_id), 2)
    
    def test_quiz_advances_to_next_question(self):
        """Test that quiz advances to next question after submission"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        self.client.get('/quiz/Linear%20Equations/')
        
        # Submit answer for first question
        response = self.client.post('/quiz/Linear%20Equations/', {
            'selected_option': '1'
        })
        
        # Should redirect to same URL (GET will show next question)
        self.assertEqual(response.status_code, 302)
        
        # Verify current_index is incremented
        session = self.client.session
        quiz_data = session['quiz']
        self.assertEqual(quiz_data['current_index'], 1)
        
        # Get next question
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify second question is displayed
        self.assertIn('Test question 2?', content)
    
    def test_quiz_displays_next_button_for_non_last_questions(self):
        """Test that Next button is displayed for non-last questions"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify Next button is present
        self.assertIn('Next Question', content)
        self.assertNotIn('Submit Quiz', content)
    
    def test_quiz_displays_submit_button_for_last_question(self):
        """Test that Submit button is displayed for last question"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz and navigate to last question
        self.client.get('/quiz/Linear%20Equations/')
        
        # Navigate to last question (question 3)
        self.client.post('/quiz/Linear%20Equations/', {'selected_option': '1'})
        self.client.get('/quiz/Linear%20Equations/')
        self.client.post('/quiz/Linear%20Equations/', {'selected_option': '1'})
        
        # Get last question
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify Submit button is present and Next button is not
        self.assertIn('Submit Quiz', content)
        self.assertNotIn('Next Question', content)
    
    def test_quiz_displays_progress_information(self):
        """Test that quiz displays progress information"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify progress information is displayed
        self.assertIn('Question 1 of 3', content)
    
    def test_quiz_allows_exactly_one_option_selection(self):
        """Test that quiz uses radio buttons for exactly one selection"""
        # Login, select class, and initialize quiz
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify radio buttons are used (type="radio")
        self.assertIn('type="radio"', content)
        self.assertIn('name="selected_option"', content)



class TestQuizTimer(TestCase):
    """
    Unit tests for quiz timer functionality
    Validates: Requirements 8.1, 8.2, 8.3, 8.4, 8.5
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
        
        # Import Question and Chapter models
        from quiz.models import Question, Chapter
        
        Chapter.objects.create(name='Linear Equations', class_level=10, subject='Algebra')
        
        # Create test questions
        for i in range(3):
            Question.objects.create(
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
    
    def test_quiz_initializes_timer_with_start_time(self):
        """Test that quiz initializes with start_time in session"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        
        # Verify start_time is stored in session
        session = self.client.session
        quiz_data = session['quiz']
        self.assertIn('start_time', quiz_data)
        self.assertIsNotNone(quiz_data['start_time'])
    
    def test_quiz_passes_remaining_seconds_to_template(self):
        """Test that quiz passes remaining_seconds to template"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        
        self.assertEqual(response.status_code, 200)
        
        # Verify remaining_seconds is in context
        self.assertIn('remaining_seconds', response.context)
        remaining_seconds = response.context['remaining_seconds']
        
        # Should be close to 7200 seconds (2 hours)
        self.assertGreater(remaining_seconds, 7190)
        self.assertLessEqual(remaining_seconds, 7200)
    
    def test_quiz_timer_display_has_data_duration_attribute(self):
        """Test that timer display element has data-duration attribute"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify timer element has data-duration attribute
        self.assertIn('id="timer"', content)
        self.assertIn('data-duration=', content)
    
    def test_quiz_includes_timer_javascript(self):
        """Test that quiz template includes timer.js script"""
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        response = self.client.get('/quiz/Linear%20Equations/')
        content = response.content.decode()
        
        # Verify timer.js is included
        self.assertIn('timer.js', content)
    
    def test_quiz_calculates_elapsed_time_correctly(self):
        """Test that quiz calculates elapsed time on subsequent requests"""
        from django.utils import timezone
        from datetime import timedelta
        
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Manually set start_time to 10 seconds ago
        session = self.client.session
        quiz_data = session['quiz']
        past_time = timezone.now() - timedelta(seconds=10)
        quiz_data['start_time'] = past_time.isoformat()
        session['quiz'] = quiz_data
        session.save()
        
        # Get quiz again
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Verify remaining_seconds is reduced
        remaining_seconds = response.context['remaining_seconds']
        self.assertLess(remaining_seconds, 7200)
        self.assertGreater(remaining_seconds, 7180)  # Should be around 7190
    
    def test_quiz_redirects_when_time_expires(self):
        """Test that quiz redirects to submission when time expires"""
        from django.utils import timezone
        from datetime import timedelta
        
        # Login and select class
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Initialize quiz
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Manually set start_time to more than 2 hours ago
        session = self.client.session
        quiz_data = session['quiz']
        past_time = timezone.now() - timedelta(hours=3)
        quiz_data['start_time'] = past_time.isoformat()
        session['quiz'] = quiz_data
        session.save()
        
        # Get quiz again - should redirect to submission
        response = self.client.get('/quiz/Linear%20Equations/')
        
        # Should redirect to submission
        self.assertEqual(response.status_code, 302)
        self.assertIn('/submit/', response.url)
