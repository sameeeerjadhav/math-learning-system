"""
Forms for authentication app
"""
from django import forms
from django.core.validators import EmailValidator
from django.core.exceptions import ValidationError
from .models import User


class RegistrationForm(forms.Form):
    """
    Form for student registration with validation
    """
    full_name = forms.CharField(
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your full name'
        }),
        label='Full Name'
    )
    
    email = forms.EmailField(
        required=True,
        validators=[EmailValidator(message='Please enter a valid email address')],
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your email address'
        }),
        label='Email'
    )
    
    class_level = forms.ChoiceField(
        required=True,
        choices=[(i, f'Class {i}') for i in range(5, 11)],
        widget=forms.Select(attrs={
            'class': 'form-input'
        }),
        label='Class Level'
    )
    
    password = forms.CharField(
        required=True,
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter password (min 8 characters)'
        }),
        label='Password'
    )
    
    confirm_password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Confirm your password'
        }),
        label='Confirm Password'
    )
    
    def clean_email(self):
        """
        Validate email uniqueness
        """
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exists():
            raise ValidationError(
                'This email is already registered. Please use a different email or log in.'
            )
        return email
    
    def clean(self):
        """
        Validate password match
        """
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
            raise ValidationError({
                'confirm_password': 'Passwords do not match. Please try again.'
            })
        
        return cleaned_data


class LoginForm(forms.Form):
    """
    Form for user login
    """
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your email address'
        }),
        label='Email'
    )
    
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter your password'
        }),
        label='Password'
    )
