from django.test import TestCase
from authentication.models import User


class UserModelTest(TestCase):
    """Test cases for User model password hashing"""
    
    def test_set_password_hashes_password(self):
        """Test that set_password() hashes the password"""
        user = User(
            full_name="Test User",
            email="test@example.com",
            role="student",
            class_level=10
        )
        raw_password = "testpassword123"
        user.set_password(raw_password)
        
        # Password should be hashed, not stored as plaintext
        self.assertNotEqual(user.password, raw_password)
        self.assertTrue(len(user.password) > 20)  # Hashed passwords are long
    
    def test_check_password_verifies_correct_password(self):
        """Test that check_password() returns True for correct password"""
        user = User(
            full_name="Test User",
            email="test@example.com",
            role="student",
            class_level=10
        )
        raw_password = "testpassword123"
        user.set_password(raw_password)
        user.save()
        
        # Correct password should verify
        self.assertTrue(user.check_password(raw_password))
    
    def test_check_password_rejects_incorrect_password(self):
        """Test that check_password() returns False for incorrect password"""
        user = User(
            full_name="Test User",
            email="test@example.com",
            role="student",
            class_level=10
        )
        raw_password = "testpassword123"
        user.set_password(raw_password)
        user.save()
        
        # Incorrect password should not verify
        self.assertFalse(user.check_password("wrongpassword"))
    
    def test_user_creation_with_all_fields(self):
        """Test creating a user with all required fields"""
        user = User(
            full_name="John Doe",
            email="john@example.com",
            role="student",
            class_level=8
        )
        user.set_password("securepassword")
        user.save()
        
        # Verify user was saved
        saved_user = User.objects.get(email="john@example.com")
        self.assertEqual(saved_user.full_name, "John Doe")
        self.assertEqual(saved_user.role, "student")
        self.assertEqual(saved_user.class_level, 8)
        self.assertTrue(saved_user.check_password("securepassword"))


class RegistrationViewTest(TestCase):
    """Test cases for registration view and form"""
    
    def test_registration_page_loads(self):
        """Test that registration page loads successfully"""
        response = self.client.get('/register/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create Your Account')
    
    def test_successful_registration(self):
        """Test successful registration with valid data"""
        response = self.client.post('/register/', {
            'full_name': 'Jane Doe',
            'email': 'jane@example.com',
            'class_level': '8',
            'password': 'SecurePass123',
            'confirm_password': 'SecurePass123'
        })
        
        # Should redirect to login page
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
        
        # User should be created with student role
        user = User.objects.get(email='jane@example.com')
        self.assertEqual(user.full_name, 'Jane Doe')
        self.assertEqual(user.role, 'student')
        self.assertEqual(user.class_level, 8)
        
        # Password should be hashed
        self.assertNotEqual(user.password, 'SecurePass123')
        self.assertTrue(user.check_password('SecurePass123'))
    
    def test_registration_with_invalid_email(self):
        """Test registration with invalid email format"""
        response = self.client.post('/register/', {
            'full_name': 'Test User',
            'email': 'invalid-email',
            'password': 'SecurePass123',
            'confirm_password': 'SecurePass123'
        })
        
        # Should stay on registration page
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'valid email')
        
        # User should not be created
        self.assertEqual(User.objects.filter(full_name='Test User').count(), 0)
    
    def test_registration_with_duplicate_email(self):
        """Test registration with already registered email"""
        # Create existing user
        existing_user = User(
            full_name='Existing User',
            email='existing@example.com',
            role='student'
        )
        existing_user.set_password('password123')
        existing_user.save()
        
        # Try to register with same email
        response = self.client.post('/register/', {
            'full_name': 'New User',
            'email': 'existing@example.com',
            'password': 'SecurePass123',
            'confirm_password': 'SecurePass123'
        })
        
        # Should stay on registration page with error
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'already registered')
        
        # Should still only have one user with this email
        self.assertEqual(User.objects.filter(email='existing@example.com').count(), 1)
    
    def test_registration_with_password_mismatch(self):
        """Test registration when passwords don't match"""
        response = self.client.post('/register/', {
            'full_name': 'Test User',
            'email': 'test@example.com',
            'password': 'SecurePass123',
            'confirm_password': 'DifferentPass456'
        })
        
        # Should stay on registration page with error
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'do not match')
        
        # User should not be created
        self.assertEqual(User.objects.filter(email='test@example.com').count(), 0)
    
    def test_registration_with_short_password(self):
        """Test registration with password shorter than 8 characters"""
        response = self.client.post('/register/', {
            'full_name': 'Test User',
            'email': 'test@example.com',
            'password': 'short',
            'confirm_password': 'short'
        })
        
        # Should stay on registration page with error
        self.assertEqual(response.status_code, 200)
        
        # User should not be created
        self.assertEqual(User.objects.filter(email='test@example.com').count(), 0)
    
    def test_registration_with_missing_fields(self):
        """Test registration with missing required fields"""
        response = self.client.post('/register/', {
            'full_name': '',
            'email': 'test@example.com',
            'password': 'SecurePass123',
            'confirm_password': 'SecurePass123'
        })
        
        # Should stay on registration page
        self.assertEqual(response.status_code, 200)
        
        # User should not be created
        self.assertEqual(User.objects.filter(email='test@example.com').count(), 0)
    
    def test_registration_redirects_if_already_logged_in(self):
        """Test that logged-in users are redirected from registration page"""
        # Create and login a user
        user = User(
            full_name='Logged In User',
            email='loggedin@example.com',
            role='student'
        )
        user.set_password('password123')
        user.save()
        
        # Simulate logged-in session
        session = self.client.session
        session['user_id'] = user.id
        session['role'] = 'student'
        session.save()
        
        # Try to access registration page
        response = self.client.get('/register/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)



class LoginViewTest(TestCase):
    """Test cases for login view and session management"""
    
    def setUp(self):
        """Create test users for login tests"""
        # Create student user
        self.student = User(
            full_name='Student User',
            email='student@example.com',
            role='student',
            class_level=10
        )
        self.student.set_password('StudentPass123')
        self.student.save()
        
        # Create admin user
        self.admin = User(
            full_name='Admin User',
            email='admin@example.com',
            role='admin'
        )
        self.admin.set_password('AdminPass123')
        self.admin.save()
    
    def test_login_page_loads(self):
        """Test that login page loads successfully"""
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome Back')
    
    def test_successful_student_login(self):
        """Test successful login with student credentials"""
        response = self.client.post('/login/', {
            'email': 'student@example.com',
            'password': 'StudentPass123'
        })
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('/class-selection/', response.url)
        
        # Session should be created with user_id and role
        session = self.client.session
        self.assertEqual(session['user_id'], self.student.id)
        self.assertEqual(session['role'], 'student')
    
    def test_successful_admin_login(self):
        """Test successful login with admin credentials"""
        response = self.client.post('/login/', {
            'email': 'admin@example.com',
            'password': 'AdminPass123'
        })
        
        # Should redirect to admin panel
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin-panel/', response.url)
        
        # Session should be created with user_id and role
        session = self.client.session
        self.assertEqual(session['user_id'], self.admin.id)
        self.assertEqual(session['role'], 'admin')
    
    def test_login_with_nonexistent_email(self):
        """Test login with email that doesn't exist"""
        response = self.client.post('/login/', {
            'email': 'nonexistent@example.com',
            'password': 'SomePassword123'
        })
        
        # Should stay on login page with generic error
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid email or password')
        
        # Session should not be created
        session = self.client.session
        self.assertNotIn('user_id', session)
    
    def test_login_with_incorrect_password(self):
        """Test login with incorrect password"""
        response = self.client.post('/login/', {
            'email': 'student@example.com',
            'password': 'WrongPassword123'
        })
        
        # Should stay on login page with generic error
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Invalid email or password')
        
        # Session should not be created
        session = self.client.session
        self.assertNotIn('user_id', session)
    
    def test_login_error_message_is_generic(self):
        """Test that error message doesn't reveal which credential was wrong"""
        # Test with wrong email
        response1 = self.client.post('/login/', {
            'email': 'wrong@example.com',
            'password': 'StudentPass123'
        })
        
        # Test with wrong password
        response2 = self.client.post('/login/', {
            'email': 'student@example.com',
            'password': 'WrongPassword'
        })
        
        # Both should show the same generic error message
        self.assertContains(response1, 'Invalid email or password')
        self.assertContains(response2, 'Invalid email or password')
    
    def test_login_with_empty_fields(self):
        """Test login with empty email or password"""
        response = self.client.post('/login/', {
            'email': '',
            'password': ''
        })
        
        # Should stay on login page
        self.assertEqual(response.status_code, 200)
        
        # Session should not be created
        session = self.client.session
        self.assertNotIn('user_id', session)
    
    def test_login_redirects_if_already_logged_in_student(self):
        """Test that logged-in students are redirected from login page"""
        # Simulate logged-in session
        session = self.client.session
        session['user_id'] = self.student.id
        session['role'] = 'student'
        session.save()
        
        # Try to access login page
        response = self.client.get('/login/')
        
        # Should redirect to class selection
        self.assertEqual(response.status_code, 302)
        self.assertIn('/class-selection/', response.url)
    
    def test_login_redirects_if_already_logged_in_admin(self):
        """Test that logged-in admins are redirected from login page"""
        # Simulate logged-in session
        session = self.client.session
        session['user_id'] = self.admin.id
        session['role'] = 'admin'
        session.save()
        
        # Try to access login page
        response = self.client.get('/login/')
        
        # Should redirect to admin panel
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin-panel/', response.url)
    
    def test_session_persists_across_requests(self):
        """Test that session data persists after login"""
        # Login
        self.client.post('/login/', {
            'email': 'student@example.com',
            'password': 'StudentPass123'
        })
        
        # Make another request
        response = self.client.get('/login/')
        
        # Session should still exist and redirect
        self.assertEqual(response.status_code, 302)
        session = self.client.session
        self.assertEqual(session['user_id'], self.student.id)
        self.assertEqual(session['role'], 'student')



class AuthenticationDecoratorsTest(TestCase):
    """Test cases for login_required and admin_required decorators"""
    
    def setUp(self):
        """Create test users"""
        # Create student user
        self.student = User(
            full_name='Student User',
            email='student@example.com',
            role='student',
            class_level=10
        )
        self.student.set_password('StudentPass123')
        self.student.save()
        
        # Create admin user
        self.admin = User(
            full_name='Admin User',
            email='admin@example.com',
            role='admin'
        )
        self.admin.set_password('AdminPass123')
        self.admin.save()
        
        # Create test URLs for decorator testing
        from django.urls import path
        from django.http import HttpResponse
        from authentication.views import login_required, admin_required
        
        @login_required
        def test_protected_view(request):
            return HttpResponse('Protected content')
        
        @admin_required
        def test_admin_view(request):
            return HttpResponse('Admin content')
        
        # Store views for testing
        self.protected_view = test_protected_view
        self.admin_view = test_admin_view
    
    def test_login_required_redirects_unauthenticated_user(self):
        """Test that login_required decorator redirects unauthenticated users"""
        # Create a simple view to test
        from django.urls import path
        from django.conf.urls import include
        from django.http import HttpResponse
        from authentication.views import login_required
        
        # We'll test by checking if accessing a protected page redirects
        # Since we can't easily add test URLs, we'll test the decorator directly
        from django.test import RequestFactory
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware
        
        factory = RequestFactory()
        request = factory.get('/protected/')
        
        # Add session middleware
        middleware = SessionMiddleware(lambda x: None)
        middleware.process_request(request)
        request.session.save()
        
        # Add messages middleware
        setattr(request, '_messages', FallbackStorage(request))
        
        response = self.protected_view(request)
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_login_required_allows_authenticated_user(self):
        """Test that login_required decorator allows authenticated users"""
        from django.test import RequestFactory
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware
        
        factory = RequestFactory()
        request = factory.get('/protected/')
        
        # Add session middleware
        middleware = SessionMiddleware(lambda x: None)
        middleware.process_request(request)
        
        # Set session data
        request.session['user_id'] = self.student.id
        request.session['role'] = 'student'
        request.session.save()
        
        # Add messages middleware
        setattr(request, '_messages', FallbackStorage(request))
        
        response = self.protected_view(request)
        
        # Should allow access
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), 'Protected content')
    
    def test_admin_required_redirects_unauthenticated_user(self):
        """Test that admin_required decorator redirects unauthenticated users"""
        from django.test import RequestFactory
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware
        
        factory = RequestFactory()
        request = factory.get('/admin-protected/')
        
        # Add session middleware
        middleware = SessionMiddleware(lambda x: None)
        middleware.process_request(request)
        request.session.save()
        
        # Add messages middleware
        setattr(request, '_messages', FallbackStorage(request))
        
        response = self.admin_view(request)
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_admin_required_redirects_student_user(self):
        """Test that admin_required decorator redirects non-admin users"""
        from django.test import RequestFactory
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware
        
        factory = RequestFactory()
        request = factory.get('/admin-protected/')
        
        # Add session middleware
        middleware = SessionMiddleware(lambda x: None)
        middleware.process_request(request)
        
        # Set session data for student
        request.session['user_id'] = self.student.id
        request.session['role'] = 'student'
        request.session.save()
        
        # Add messages middleware
        setattr(request, '_messages', FallbackStorage(request))
        
        response = self.admin_view(request)
        
        # Should redirect to login with error
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_admin_required_allows_admin_user(self):
        """Test that admin_required decorator allows admin users"""
        from django.test import RequestFactory
        from django.contrib.messages.storage.fallback import FallbackStorage
        from django.contrib.sessions.middleware import SessionMiddleware
        
        factory = RequestFactory()
        request = factory.get('/admin-protected/')
        
        # Add session middleware
        middleware = SessionMiddleware(lambda x: None)
        middleware.process_request(request)
        
        # Set session data for admin
        request.session['user_id'] = self.admin.id
        request.session['role'] = 'admin'
        request.session.save()
        
        # Add messages middleware
        setattr(request, '_messages', FallbackStorage(request))
        
        response = self.admin_view(request)
        
        # Should allow access
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), 'Admin content')


class LogoutViewTest(TestCase):
    """Test cases for logout functionality"""
    
    def setUp(self):
        """Create test user"""
        self.user = User(
            full_name='Test User',
            email='test@example.com',
            role='student',
            class_level=10
        )
        self.user.set_password('TestPass123')
        self.user.save()
    
    def test_logout_destroys_session(self):
        """Test that logout destroys the session"""
        # Login first
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Verify session exists
        self.assertIn('user_id', self.client.session)
        
        # Logout
        response = self.client.get('/logout/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
        
        # Session should be destroyed
        self.assertNotIn('user_id', self.client.session)
        self.assertNotIn('role', self.client.session)
    
    def test_logout_via_post_request(self):
        """Test that logout works with POST request"""
        # Login first
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Logout via POST
        response = self.client.post('/logout/')
        
        # Should redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
        
        # Session should be destroyed
        self.assertNotIn('user_id', self.client.session)
    
    def test_logout_shows_success_message(self):
        """Test that logout displays a success message"""
        # Login first
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session.save()
        
        # Logout and follow redirect
        response = self.client.get('/logout/', follow=True)
        
        # Should show success message
        messages = list(response.context['messages'])
        self.assertEqual(len(messages), 1)
        self.assertIn('logged out successfully', str(messages[0]))
    
    def test_logout_when_not_logged_in(self):
        """Test that logout works even when not logged in"""
        # Try to logout without being logged in
        response = self.client.get('/logout/')
        
        # Should still redirect to login
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)
    
    def test_logout_clears_all_session_data(self):
        """Test that logout clears all session data including class selection"""
        # Login and set additional session data
        session = self.client.session
        session['user_id'] = self.user.id
        session['role'] = 'student'
        session['selected_class'] = 10
        session.save()
        
        # Verify all session data exists
        self.assertIn('user_id', self.client.session)
        self.assertIn('role', self.client.session)
        self.assertIn('selected_class', self.client.session)
        
        # Logout
        self.client.get('/logout/')
        
        # All session data should be cleared
        self.assertNotIn('user_id', self.client.session)
        self.assertNotIn('role', self.client.session)
        self.assertNotIn('selected_class', self.client.session)
