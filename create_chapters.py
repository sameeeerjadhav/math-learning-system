#!/usr/bin/env python
"""
Script to create sample chapters for the Online Math Learning System
Run this: python create_chapters.py
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from quiz.models import Chapter

def create_chapters():
    """Create sample chapters for Classes 5-10"""
    print("Creating sample chapters for all classes...")
    
    # Check if chapters already exist
    existing_count = Chapter.objects.count()
    print(f"Current chapters in database: {existing_count}")
    
    # Define chapters for each class
    chapters_data = {
        5: ['Basic Arithmetic', 'Fractions', 'Decimals', 'Geometry Basics'],
        6: ['Linear Equations', 'Ratios and Proportions', 'Basic Geometry', 'Data Handling'],
        7: ['Algebraic Expressions', 'Simple Equations', 'Lines and Angles', 'Perimeter and Area'],
        8: ['Linear Equations in One Variable', 'Quadrilaterals', 'Mensuration', 'Introduction to Graphs'],
        9: ['Polynomials', 'Linear Equations in Two Variables', 'Triangles', 'Circles', 'Probability'],
        10: ['Linear Equations', 'Quadratic Equations', 'Arithmetic Progression', 'Triangles', 
             'Circles', 'Coordinate Geometry', 'Trigonometric Ratios', 'Heights and Distances',
             'Trigonometric Identities', 'Basic Probability', 'Probability Distributions', 
             'Conditional Probability']
    }
    
    # Subject mapping for chapters
    subject_map = {
        'Linear Equations': 'Algebra',
        'Quadratic Equations': 'Algebra',
        'Arithmetic Progression': 'Algebra',
        'Polynomials': 'Algebra',
        'Algebraic Expressions': 'Algebra',
        'Simple Equations': 'Algebra',
        'Linear Equations in One Variable': 'Algebra',
        'Linear Equations in Two Variables': 'Algebra',
        'Ratios and Proportions': 'Algebra',
        'Basic Arithmetic': 'Algebra',
        'Fractions': 'Algebra',
        'Decimals': 'Algebra',
        
        'Triangles': 'Geometry',
        'Circles': 'Geometry',
        'Coordinate Geometry': 'Geometry',
        'Geometry Basics': 'Geometry',
        'Basic Geometry': 'Geometry',
        'Lines and Angles': 'Geometry',
        'Quadrilaterals': 'Geometry',
        'Perimeter and Area': 'Geometry',
        'Mensuration': 'Geometry',
        
        'Trigonometric Ratios': 'Trigonometry',
        'Heights and Distances': 'Trigonometry',
        'Trigonometric Identities': 'Trigonometry',
        
        'Basic Probability': 'Probability',
        'Probability Distributions': 'Probability',
        'Conditional Probability': 'Probability',
        'Probability': 'Probability',
        
        'Data Handling': 'Other',
        'Introduction to Graphs': 'Other',
    }
    
    created_count = 0
    skipped_count = 0
    
    for class_level, chapter_names in chapters_data.items():
        for chapter_name in chapter_names:
            # Check if chapter already exists
            if Chapter.objects.filter(name=chapter_name, class_level=class_level).exists():
                skipped_count += 1
                continue
            
            # Create chapter
            subject = subject_map.get(chapter_name, 'Other')
            Chapter.objects.create(
                name=chapter_name,
                class_level=class_level,
                subject=subject,
                description=f'Learn about {chapter_name} for Class {class_level}'
            )
            created_count += 1
            print(f"  ✓ Created: {chapter_name} (Class {class_level}, {subject})")
    
    print(f"\n✓ Created {created_count} new chapters")
    print(f"  Skipped {skipped_count} existing chapters")
    print(f"  Total chapters in database: {Chapter.objects.count()}")
    print("\nChapters created successfully!")
    print("Students can now see chapters for their class when they log in.")

if __name__ == '__main__':
    try:
        create_chapters()
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nMake sure:")
        print("1. MySQL is running on port 3307")
        print("2. Database exists: CREATE DATABASE online_math_learning;")
        print("3. Migrations are applied: python manage.py migrate")
