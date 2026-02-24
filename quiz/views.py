from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib import messages
from django.utils import timezone
from authentication.views import login_required
from authentication.models import User
from .models import Question, Chapter


@login_required
def class_selection_view(request):
    """
    Display class selection - Students can only select their registered class
    Admins can select any class
    
    Validates: Requirements 4.1, 4.2, 4.3, 3.2
    """
    # Get user from session
    user_id = request.session.get('user_id')
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'GET':
        # For students, auto-select their class and redirect
        if user.role == 'student':
            request.session['selected_class'] = user.class_level
            return redirect('/quiz/chapters/')
        
        # For admins, show all classes
        classes = list(range(5, 11))  # [5, 6, 7, 8, 9, 10]
        return render(request, 'quiz/class_selection.html', {'classes': classes})
    
    elif request.method == 'POST':
        # Get selected class from form
        selected_class = request.POST.get('class_level')
        
        # Validate class selection
        if selected_class:
            try:
                class_level = int(selected_class)
                if 5 <= class_level <= 10:
                    # For students, only allow their registered class
                    if user.role == 'student' and class_level != user.class_level:
                        messages.error(request, f'You can only access Class {user.class_level} quizzes.')
                        return redirect('/quiz/class-selection/')
                    
                    # Store selected class in session
                    request.session['selected_class'] = class_level
                    messages.success(request, f'Class {class_level} selected successfully!')
                    
                    # Redirect to chapter list
                    return redirect('/quiz/chapters/')
                else:
                    messages.error(request, 'Please select a valid class (5-10).')
            except ValueError:
                messages.error(request, 'Invalid class selection.')
        else:
            messages.error(request, 'Please select a class.')
        
        # If validation fails, re-display the form
        classes = list(range(5, 11))
        return render(request, 'quiz/class_selection.html', {'classes': classes})


@login_required
def chapter_list_view(request):
    """
    Display chapters dynamically from Chapter model
    Organized by subject area for the selected class
    
    Validates: Requirements 5.1, 5.2
    """
    # Get selected class from session
    selected_class = request.session.get('selected_class')
    
    # If no class selected, redirect to class selection
    if not selected_class:
        messages.error(request, 'Please select a class first.')
        return redirect('/quiz/class-selection/')
    
    # Get chapters from database for this class level
    chapters = Chapter.objects.filter(
        class_level=selected_class
    ).order_by('subject', 'name')
    
    # Organize chapters by subject
    chapter_structure = {}
    for chapter in chapters:
        subject = chapter.subject
        if subject not in chapter_structure:
            chapter_structure[subject] = []
        chapter_structure[subject].append(chapter.name)
    
    context = {
        'selected_class': selected_class,
        'chapter_structure': chapter_structure,
        'total_chapters': chapters.count()
    }
    
    return render(request, 'quiz/chapter_list.html', context)


@login_required
def concept_view(request, chapter):
    """
    Display concept page for a chapter with definition, standard forms, and methods
    Provide "Start Quiz" button to redirect to quiz page
    
    Only shows chapters that exist in the database for the selected class
    
    Validates: Requirements 6.1, 6.2, 6.3, 6.4, 5.3
    """
    # Get selected class from session
    selected_class = request.session.get('selected_class')
    
    # If no class selected, redirect to class selection
    if not selected_class:
        messages.error(request, 'Please select a class first.')
        return redirect('/quiz/class-selection/')
    
    # Check if chapter exists in database for this class level
    try:
        chapter_obj = Chapter.objects.get(
            name=chapter,
            class_level=selected_class
        )
    except Chapter.DoesNotExist:
        messages.error(request, f'Chapter "{chapter}" not found for Class {selected_class}.')
        return redirect('/quiz/chapters/')
    
    # Check if there are any questions for this chapter
    from .models import Question
    question_count = Question.objects.filter(
        class_level=selected_class,
        chapter=chapter
    ).count()
    
    context = {
        'selected_class': selected_class,
        'chapter': chapter_obj,
        'question_count': question_count,
    }
    
    return render(request, 'quiz/concept.html', context)


@login_required
def quiz_view(request, chapter):
    """
    Manages quiz session and displays questions one at a time
    
    On quiz start (GET with no session):
    - Fetch questions for selected class and chapter
    - Store question IDs, answers dict, start_time, current_index in session
    - Initialize quiz session data structure
    
    On question navigation (POST):
    - Save selected answer to session
    - Increment question index
    - Display next question or redirect to submit
    
    Validates: Requirements 11.1, 11.2, 7.1, 7.2, 7.3, 7.4, 7.5
    """
    # Get selected class from session
    selected_class = request.session.get('selected_class')
    
    # If no class selected, redirect to class selection
    if not selected_class:
        messages.error(request, 'Please select a class first.')
        return redirect('/quiz/class-selection/')
    
    # Initialize quiz session if not exists
    if 'quiz' not in request.session or request.session['quiz'].get('chapter') != chapter:
        # Fetch questions for selected class and chapter
        questions = Question.objects.filter(
            class_level=selected_class,
            chapter=chapter
        ).order_by('id')
        
        # Check if questions exist
        if not questions.exists():
            messages.error(request, f'No questions available for {chapter}. Please contact support.')
            return redirect('/quiz/chapters/')
        
        # Initialize quiz session data structure
        request.session['quiz'] = {
            'chapter': chapter,
            'question_ids': list(questions.values_list('id', flat=True)),
            'answers': {},  # question_id -> selected_option
            'start_time': timezone.now().isoformat(),
            'current_index': 0,
        }
        request.session.modified = True
    
    # Handle POST request (save answer and navigate)
    if request.method == 'POST':
        quiz_data = request.session['quiz']
        current_index = quiz_data['current_index']
        question_ids = quiz_data['question_ids']
        
        # Get current question ID
        if current_index < len(question_ids):
            current_question_id = question_ids[current_index]
            
            # Save selected answer to session
            selected_option = request.POST.get('selected_option')
            if selected_option:
                quiz_data['answers'][str(current_question_id)] = int(selected_option)
                request.session.modified = True
        
        # Check if this is the last question and submit button was clicked
        if 'submit_quiz' in request.POST:
            # Redirect to quiz submission in scoring module
            return redirect(f'/scoring/submit/{chapter}/')
        
        # Increment question index for next question
        quiz_data['current_index'] += 1
        request.session.modified = True
        
        # If we've gone past the last question, redirect to submit
        if quiz_data['current_index'] >= len(question_ids):
            return redirect(f'/scoring/submit/{chapter}/')
        
        # Redirect to GET to display next question
        return redirect(f'/quiz/{chapter}/')
    
    # Handle GET request (display current question)
    quiz_data = request.session['quiz']
    current_index = quiz_data['current_index']
    question_ids = quiz_data['question_ids']
    
    # Check if we're at or past the last question
    if current_index >= len(question_ids):
        return redirect(f'/scoring/submit/{chapter}/')
    
    # Get current question
    current_question_id = question_ids[current_index]
    question = Question.objects.get(id=current_question_id)
    
    # Check if this is the last question
    is_last_question = (current_index == len(question_ids) - 1)
    
    # Get previously selected answer if any
    selected_answer = quiz_data['answers'].get(str(current_question_id))
    
    # Calculate quiz progress
    progress = {
        'current': current_index + 1,
        'total': len(question_ids),
        'percentage': int(((current_index + 1) / len(question_ids)) * 100)
    }
    
    # Calculate remaining time for timer
    from datetime import datetime
    start_time_str = quiz_data['start_time']
    start_time = datetime.fromisoformat(start_time_str)
    
    # Make start_time timezone-aware if it isn't already
    if timezone.is_naive(start_time):
        start_time = timezone.make_aware(start_time)
    
    # Calculate elapsed time in seconds
    elapsed_seconds = int((timezone.now() - start_time).total_seconds())
    
    # Quiz duration is 2 hours (7200 seconds)
    quiz_duration = 7200
    remaining_seconds = max(0, quiz_duration - elapsed_seconds)
    
    # If time has expired, auto-submit the quiz
    if remaining_seconds == 0:
        return redirect(f'/scoring/submit/{chapter}/')
    
    context = {
        'chapter': chapter,
        'question': question,
        'is_last_question': is_last_question,
        'selected_answer': selected_answer,
        'progress': progress,
        'remaining_seconds': remaining_seconds,
    }
    
    return render(request, 'quiz/quiz.html', context)
