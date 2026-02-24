"""
Forms for admin panel question management
"""
from django import forms
from quiz.models import Question, Chapter


class QuestionForm(forms.ModelForm):
    """
    Form for creating and editing questions
    Allows selecting chapters from database based on class level
    
    Validates:
    - All fields are required
    - correct_option must be between 1-4
    
    Requirements: 15.1, 15.2
    """
    
    class Meta:
        model = Question
        fields = [
            'class_level',
            'chapter',
            'concept',
            'question_text',
            'option1',
            'option2',
            'option3',
            'option4',
            'correct_option'
        ]
        widgets = {
            'class_level': forms.Select(
                choices=[(i, f'Class {i}') for i in range(5, 11)],
                attrs={'class': 'form-control', 'id': 'id_class_level'}
            ),
            'chapter': forms.Select(
                attrs={'class': 'form-control', 'id': 'id_chapter'}
            ),
            'concept': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Solving linear equations in one variable'
            }),
            'question_text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter the question text'
            }),
            'option1': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Option 1'
            }),
            'option2': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Option 2'
            }),
            'option3': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Option 3'
            }),
            'option4': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Option 4'
            }),
            'correct_option': forms.Select(
                choices=[(i, f'Option {i}') for i in range(1, 5)],
                attrs={'class': 'form-control'}
            ),
        }
        labels = {
            'class_level': 'Class Level',
            'chapter': 'Chapter',
            'concept': 'Concept',
            'question_text': 'Question Text',
            'option1': 'Option 1',
            'option2': 'Option 2',
            'option3': 'Option 3',
            'option4': 'Option 4',
            'correct_option': 'Correct Option',
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # Get initial class level from instance or form data
        class_level = None
        if self.instance and self.instance.pk:
            class_level = self.instance.class_level
        elif self.data.get('class_level'):
            try:
                class_level = int(self.data.get('class_level'))
            except (ValueError, TypeError):
                pass
        
        # Populate chapter dropdown with chapters from database
        if class_level:
            # Filter chapters by class level
            chapters = Chapter.objects.filter(class_level=class_level).order_by('subject', 'name')
            chapter_choices = [('', '-- Select Chapter --')]
            
            # Group chapters by subject
            current_subject = None
            for chapter in chapters:
                if chapter.subject != current_subject:
                    if current_subject is not None:
                        chapter_choices.append(('', '---'))  # Separator
                    current_subject = chapter.subject
                chapter_choices.append((chapter.name, f"{chapter.name} ({chapter.subject})"))
            
            self.fields['chapter'].widget.choices = chapter_choices
        else:
            # No class level selected yet - show all chapters
            chapters = Chapter.objects.all().order_by('class_level', 'subject', 'name')
            chapter_choices = [('', '-- Select Class Level First --')]
            for chapter in chapters:
                chapter_choices.append((chapter.name, f"{chapter.name} (Class {chapter.class_level} - {chapter.subject})"))
            self.fields['chapter'].widget.choices = chapter_choices
    
    def clean(self):
        """
        Validate form data
        
        Validates:
        - All fields are populated (required)
        - correct_option is between 1-4
        - Chapter exists for the selected class level
        
        Requirements: 15.2
        """
        cleaned_data = super().clean()
        
        # Check all required fields are populated
        required_fields = [
            'class_level', 'chapter', 'concept', 'question_text',
            'option1', 'option2', 'option3', 'option4', 'correct_option'
        ]
        
        for field in required_fields:
            if not cleaned_data.get(field):
                self.add_error(field, 'This field is required.')
        
        # Validate correct_option is between 1-4
        correct_option = cleaned_data.get('correct_option')
        if correct_option is not None:
            if correct_option < 1 or correct_option > 4:
                self.add_error(
                    'correct_option',
                    'Correct option must be between 1 and 4.'
                )
        
        # Validate chapter exists for the selected class level
        class_level = cleaned_data.get('class_level')
        chapter_name = cleaned_data.get('chapter')
        
        if class_level and chapter_name:
            chapter_exists = Chapter.objects.filter(
                class_level=class_level,
                name=chapter_name
            ).exists()
            
            if not chapter_exists:
                self.add_error(
                    'chapter',
                    f'Chapter "{chapter_name}" does not exist for Class {class_level}. Please create the chapter first.'
                )
        
        return cleaned_data



class ChapterForm(forms.ModelForm):
    """
    Form for creating and editing chapters
    
    Validates:
    - All fields are required except description
    - class_level must be between 5-10
    - Unique combination of name and class_level
    """
    
    class Meta:
        model = Chapter
        fields = ['name', 'class_level', 'subject', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Linear Equations'
            }),
            'class_level': forms.Select(
                choices=[(i, f'Class {i}') for i in range(5, 11)],
                attrs={'class': 'form-control'}
            ),
            'subject': forms.Select(
                attrs={'class': 'form-control'}
            ),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Brief description of the chapter (optional)'
            }),
        }
        labels = {
            'name': 'Chapter Name',
            'class_level': 'Class Level',
            'subject': 'Subject Category',
            'description': 'Description (Optional)',
        }
    
    def clean(self):
        """
        Validate form data
        
        Validates:
        - name and class_level are required
        - class_level is between 5-10
        """
        cleaned_data = super().clean()
        
        # Check required fields
        name = cleaned_data.get('name')
        class_level = cleaned_data.get('class_level')
        
        if not name:
            self.add_error('name', 'Chapter name is required.')
        
        if not class_level:
            self.add_error('class_level', 'Class level is required.')
        
        # Validate class_level range
        if class_level is not None:
            if class_level < 5 or class_level > 10:
                self.add_error('class_level', 'Class level must be between 5 and 10.')
        
        return cleaned_data
