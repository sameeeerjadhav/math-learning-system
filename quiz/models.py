from django.db import models


class Chapter(models.Model):
    """
    Model for storing chapter information

    Fields:
        name: Chapter name (e.g., 'Linear Equations')
        class_level: Student class level (5-10)
        subject: Subject category (Algebra, Geometry, Trigonometry, Probability)
        description: Brief description of the chapter
        created_at: Timestamp when chapter was created
    """
    SUBJECT_CHOICES = [
        ('Algebra', 'Algebra'),
        ('Geometry', 'Geometry'),
        ('Trigonometry', 'Trigonometry'),
        ('Probability', 'Probability'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=255)
    class_level = models.IntegerField()
    subject = models.CharField(max_length=50, choices=SUBJECT_CHOICES)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'quiz_chapter'
        unique_together = ['name', 'class_level']
        indexes = [
            models.Index(fields=['class_level', 'subject']),
        ]

    def __str__(self):
        return f"{self.name} (Class {self.class_level})"

class Question(models.Model):
    """
    Model for storing quiz questions with multiple choice options.
    
    Fields:
        class_level: Student class level (5-10)
        chapter: Chapter name (e.g., 'Linear Equations')
        concept: Concept name within the chapter
        question_text: The question text
        option1-4: Four answer options
        correct_option: The correct option number (1-4)
    """
    class_level = models.IntegerField()
    chapter = models.CharField(max_length=255)
    concept = models.CharField(max_length=255)
    question_text = models.TextField()
    option1 = models.CharField(max_length=500)
    option2 = models.CharField(max_length=500)
    option3 = models.CharField(max_length=500)
    option4 = models.CharField(max_length=500)
    correct_option = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'quiz_question'
        indexes = [
            models.Index(fields=['class_level', 'chapter']),
        ]
    
    def __str__(self):
        return f"Q{self.id}: {self.question_text[:50]}..."
