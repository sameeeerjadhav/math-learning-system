from django.shortcuts import render, redirect
from django.views import View
from django.contrib import messages
from functools import wraps
from .forms import RegistrationForm, LoginForm
from .models import User


class HomeView(View):
    """
    Landing page view for visitors.
    Shows information about the platform and encourages registration.
    """
    def get(self, request):
        # If user is already logged in, redirect to appropriate dashboard
        if 'user_id' in request.session:
            if request.session.get('role') == 'admin':
                return redirect('/analytics/dashboard/')
            else:
                return redirect('/quiz/class-selection/')
        
        return render(request, 'authentication/home.html')


def login_required(view_func):
    """
    Decorator to protect views requiring authentication.
    Redirects to login page if user is not authenticated.
    
    Validates: Requirements 3.3, 3.4, 17.2
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'user_id' not in request.session:
            messages.warning(request, 'Please log in to access this page.')
            return redirect('/login/')
        return view_func(request, *args, **kwargs)
    return wrapper


def admin_required(view_func):
    """
    Decorator to protect admin-only views.
    Redirects to login page if user is not authenticated or not an admin.
    
    Validates: Requirements 14.1, 14.3, 17.2
    """
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if 'user_id' not in request.session:
            messages.error(request, 'Please log in to access this page.')
            return redirect('/login/')
        
        if request.session.get('role') != 'admin':
            messages.error(request, 'You do not have permission to access this page.')
            return redirect('/login/')
        
        return view_func(request, *args, **kwargs)
    return wrapper


class RegistrationView(View):
    """
    Handles student registration with validation
    """
    
    def get(self, request):
        """
        Display registration form
        """
        # Redirect to class selection if already logged in
        if 'user_id' in request.session:
            if request.session.get('role') == 'student':
                return redirect('/quiz/class-selection/')
            elif request.session.get('role') == 'admin':
                return redirect('/admin-panel/')
        
        form = RegistrationForm()
        return render(request, 'authentication/register.html', {'form': form})
    
    def post(self, request):
        """
        Process registration form submission
        """
        form = RegistrationForm(request.POST)
        
        if form.is_valid():
            # Create new user with student role
            user = User(
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                class_level=int(form.cleaned_data['class_level']),
                role='student'  # Default role for registration
            )
            # Hash password before saving
            user.set_password(form.cleaned_data['password'])
            user.save()
            
            messages.success(
                request,
                'Registration successful! Please log in with your credentials.'
            )
            return redirect('/login/')
        
        # Form has validation errors - re-render with errors
        return render(request, 'authentication/register.html', {'form': form})


class LoginView(View):
    """
    Handles user authentication and session creation
    """
    
    def get(self, request):
        """
        Display login form
        """
        # Redirect to appropriate page if already logged in
        if 'user_id' in request.session:
            if request.session.get('role') == 'student':
                return redirect('/quiz/class-selection/')
            elif request.session.get('role') == 'admin':
                return redirect('/admin-panel/')
        
        form = LoginForm()
        return render(request, 'authentication/login.html', {'form': form})
    
    def post(self, request):
        """
        Process login form submission
        """
        form = LoginForm(request.POST)
        
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            try:
                # Verify email exists
                user = User.objects.get(email=email)
                
                # Verify password matches
                if user.check_password(password):
                    # Create session with user_id and role
                    request.session['user_id'] = user.id
                    request.session['role'] = user.role
                    
                    # Role-based redirect
                    if user.role == 'student':
                        return redirect('/quiz/class-selection/')
                    elif user.role == 'admin':
                        return redirect('/admin-panel/')
                else:
                    # Invalid password - generic error message
                    messages.error(request, 'Invalid email or password')
            
            except User.DoesNotExist:
                # Email not found - generic error message
                messages.error(request, 'Invalid email or password')
        
        # Form has validation errors or login failed - re-render with errors
        return render(request, 'authentication/login.html', {'form': form})


class LogoutView(View):
    """
    Handles user logout by destroying the session
    
    Validates: Requirements 3.3, 3.4, 17.2
    """
    
    def get(self, request):
        """
        Destroy session and redirect to login page
        """
        # Clear all session data
        request.session.flush()
        
        messages.success(request, 'You have been logged out successfully.')
        return redirect('/login/')
    
    def post(self, request):
        """
        Handle POST request for logout (same as GET)
        """
        # Clear all session data
        request.session.flush()
        
        messages.success(request, 'You have been logged out successfully.')
        return redirect('/login/')
