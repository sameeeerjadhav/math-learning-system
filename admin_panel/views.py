"""
Views for admin panel question management
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from django.utils.decorators import method_decorator
from django.db.models import Count
from authentication.views import admin_required
from authentication.models import User
from quiz.models import Question, Chapter
# from scoring.models import Score  # TODO: Uncomment when Score model is implemented
from .forms import QuestionForm, ChapterForm


@method_decorator(admin_required, name='dispatch')
class AdminDashboardView(View):
    """
    Admin dashboard home page with navigation and statistics
    
    Requirements: 19.2, 19.4
    """
    
    def get(self, request):
        """
        Display admin dashboard with quick stats and navigation
        
        Requirements: 19.2, 19.4
        """
        # Get statistics for dashboard
        total_questions = Question.objects.count()
        total_students = User.objects.filter(role='student').count()
        # total_quizzes = Score.objects.count()  # TODO: Uncomment when Score model is implemented
        total_quizzes = 0  # Placeholder until Score model is implemented
        
        return render(request, 'admin_panel/admin_dashboard.html', {
            'total_questions': total_questions,
            'total_students': total_students,
            'total_quizzes': total_quizzes
        })


@method_decorator(admin_required, name='dispatch')
class QuestionCreateView(View):
    """
    Handles question creation for admins
    
    Requirements: 15.1, 15.2, 15.3
    """
    
    def get(self, request):
        """
        Display question creation form
        
        Requirements: 15.1
        """
        form = QuestionForm()
        return render(request, 'admin_panel/question_form.html', {
            'form': form,
            'title': 'Create Question',
            'submit_text': 'Create Question'
        })
    
    def post(self, request):
        """
        Process question creation form submission
        
        Validates all fields and creates question in database
        
        Requirements: 15.2, 15.3
        """
        form = QuestionForm(request.POST)
        
        if form.is_valid():
            # Save question to database
            question = form.save()
            
            messages.success(
                request,
                f'Question created successfully! (ID: {question.id})'
            )
            return redirect('/admin-panel/questions/')
        
        # Form has validation errors - re-render with errors
        return render(request, 'admin_panel/question_form.html', {
            'form': form,
            'title': 'Create Question',
            'submit_text': 'Create Question'
        })



@method_decorator(admin_required, name='dispatch')
class QuestionListView(View):
    """
    Displays all questions with edit/delete buttons
    
    Requirements: 15.4
    """
    
    def get(self, request):
        """
        Display list of all questions
        
        Requirements: 15.4
        """
        questions = Question.objects.all().order_by('-created_at')
        
        return render(request, 'admin_panel/question_list.html', {
            'questions': questions
        })


@method_decorator(admin_required, name='dispatch')
class QuestionUpdateView(View):
    """
    Handles question editing for admins
    
    Requirements: 15.4, 15.5
    """
    
    def get(self, request, question_id):
        """
        Display question edit form with pre-filled data
        
        Requirements: 15.4
        """
        question = get_object_or_404(Question, id=question_id)
        form = QuestionForm(instance=question)
        
        return render(request, 'admin_panel/question_form.html', {
            'form': form,
            'title': 'Edit Question',
            'submit_text': 'Update Question',
            'question_id': question_id
        })
    
    def post(self, request, question_id):
        """
        Process question update form submission
        
        Validates all fields and updates question in database
        
        Requirements: 15.5
        """
        question = get_object_or_404(Question, id=question_id)
        form = QuestionForm(request.POST, instance=question)
        
        if form.is_valid():
            # Update question in database
            question = form.save()
            
            messages.success(
                request,
                f'Question updated successfully! (ID: {question.id})'
            )
            return redirect('/admin-panel/questions/')
        
        # Form has validation errors - re-render with errors
        return render(request, 'admin_panel/question_form.html', {
            'form': form,
            'title': 'Edit Question',
            'submit_text': 'Update Question',
            'question_id': question_id
        })


@method_decorator(admin_required, name='dispatch')
class QuestionDeleteView(View):
    """
    Handles question deletion for admins
    
    Requirements: 15.6, 15.7
    """
    
    def get(self, request, question_id):
        """
        Display confirmation dialog for deletion
        
        Requirements: 15.6
        """
        question = get_object_or_404(Question, id=question_id)
        
        return render(request, 'admin_panel/question_delete.html', {
            'question': question
        })
    
    def post(self, request, question_id):
        """
        Delete question from database
        
        Requirements: 15.7
        """
        question = get_object_or_404(Question, id=question_id)
        question_text = question.question_text[:50]
        
        # Delete question from database
        question.delete()
        
        messages.success(
            request,
            f'Question deleted successfully: "{question_text}..."'
        )
        return redirect('/admin-panel/questions/')



@method_decorator(admin_required, name='dispatch')
class ChapterListView(View):
    """
    Displays all chapters with edit/delete buttons
    Organized by class level and subject
    """
    
    def get(self, request):
        """
        Display list of all chapters organized by class level
        """
        chapters = Chapter.objects.all().order_by('class_level', 'subject', 'name')
        
        # Organize chapters by class level
        chapters_by_class = {}
        for chapter in chapters:
            class_key = f"Class {chapter.class_level}"
            if class_key not in chapters_by_class:
                chapters_by_class[class_key] = []
            chapters_by_class[class_key].append(chapter)
        
        return render(request, 'admin_panel/chapter_list.html', {
            'chapters_by_class': chapters_by_class,
            'total_chapters': chapters.count()
        })


@method_decorator(admin_required, name='dispatch')
class ChapterCreateView(View):
    """
    Handles chapter creation for admins
    """
    
    def get(self, request):
        """
        Display chapter creation form
        """
        form = ChapterForm()
        return render(request, 'admin_panel/chapter_form.html', {
            'form': form,
            'title': 'Create Chapter',
            'submit_text': 'Create Chapter'
        })
    
    def post(self, request):
        """
        Process chapter creation form submission
        """
        form = ChapterForm(request.POST)
        
        if form.is_valid():
            # Save chapter to database
            chapter = form.save()
            
            messages.success(
                request,
                f'Chapter "{chapter.name}" created successfully for Class {chapter.class_level}!'
            )
            return redirect('/admin-panel/chapters/')
        
        # Form has validation errors - re-render with errors
        return render(request, 'admin_panel/chapter_form.html', {
            'form': form,
            'title': 'Create Chapter',
            'submit_text': 'Create Chapter'
        })


@method_decorator(admin_required, name='dispatch')
class ChapterUpdateView(View):
    """
    Handles chapter editing for admins
    """
    
    def get(self, request, chapter_id):
        """
        Display chapter edit form with pre-filled data
        """
        chapter = get_object_or_404(Chapter, id=chapter_id)
        form = ChapterForm(instance=chapter)
        
        return render(request, 'admin_panel/chapter_form.html', {
            'form': form,
            'title': 'Edit Chapter',
            'submit_text': 'Update Chapter',
            'chapter_id': chapter_id
        })
    
    def post(self, request, chapter_id):
        """
        Process chapter update form submission
        """
        chapter = get_object_or_404(Chapter, id=chapter_id)
        form = ChapterForm(request.POST, instance=chapter)
        
        if form.is_valid():
            # Update chapter in database
            chapter = form.save()
            
            messages.success(
                request,
                f'Chapter "{chapter.name}" updated successfully!'
            )
            return redirect('/admin-panel/chapters/')
        
        # Form has validation errors - re-render with errors
        return render(request, 'admin_panel/chapter_form.html', {
            'form': form,
            'title': 'Edit Chapter',
            'submit_text': 'Update Chapter',
            'chapter_id': chapter_id
        })


@method_decorator(admin_required, name='dispatch')
class ChapterDeleteView(View):
    """
    Handles chapter deletion for admins
    """
    
    def get(self, request, chapter_id):
        """
        Display confirmation dialog for deletion
        """
        chapter = get_object_or_404(Chapter, id=chapter_id)
        
        # Count questions associated with this chapter
        question_count = Question.objects.filter(
            class_level=chapter.class_level,
            chapter=chapter.name
        ).count()
        
        return render(request, 'admin_panel/chapter_delete.html', {
            'chapter': chapter,
            'question_count': question_count
        })
    
    def post(self, request, chapter_id):
        """
        Delete chapter from database
        """
        chapter = get_object_or_404(Chapter, id=chapter_id)
        chapter_name = chapter.name
        
        # Delete chapter from database
        chapter.delete()
        
        messages.success(
            request,
            f'Chapter "{chapter_name}" deleted successfully!'
        )
        return redirect('/admin-panel/chapters/')
