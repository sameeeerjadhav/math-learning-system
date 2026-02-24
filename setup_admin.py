#!/usr/bin/env python
"""
Quick setup script to create admin user and sample questions
Run this after migrations: python setup_admin.py
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from authentication.models import User
from quiz.models import Question, Chapter

def create_admin():
    """Create admin user with predefined credentials"""
    print("Creating admin user...")
    
    # Check if admin already exists
    if User.objects.filter(email='admin@mathlearning.com').exists():
        print("✓ Admin user already exists!")
        print("  Email: admin@mathlearning.com")
        print("  Password: admin123")
        return
    
    # Create admin user
    admin = User(
        full_name='Admin User',
        email='admin@mathlearning.com',
        class_level=10,
        role='admin'
    )
    admin.set_password('admin123')
    admin.save()
    
    print("✓ Admin user created successfully!")
    print("  Email: admin@mathlearning.com")
    print("  Password: admin123")


def create_sample_chapters():
    """Create sample chapters for Class 10"""
    print("\nCreating sample chapters...")
    
    # Check if chapters already exist
    existing_count = Chapter.objects.count()
    if existing_count > 0:
        print(f"✓ {existing_count} chapters already exist in database")
        return
    
    chapters = [
        # Algebra
        {
            'name': 'Linear Equations',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Learn about linear equations, slope-intercept form, and solving systems of equations.'
        },
        {
            'name': 'Quadratic Equations',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Master quadratic equations, factoring, discriminant, and the quadratic formula.'
        },
        {
            'name': 'Arithmetic Progression',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Understand arithmetic sequences, common difference, and sum of terms.'
        },
        
        # Geometry
        {
            'name': 'Triangles',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Study triangle properties, congruence, similarity, and the Pythagorean theorem.'
        },
        {
            'name': 'Circles',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Explore circle properties, tangents, chords, and arc calculations.'
        },
        {
            'name': 'Coordinate Geometry',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Learn distance formula, midpoint formula, slope, and area calculations.'
        },
        
        # Trigonometry
        {
            'name': 'Trigonometric Ratios',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Master sine, cosine, tangent, and their reciprocal ratios.'
        },
        {
            'name': 'Heights and Distances',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Apply trigonometry to solve real-world height and distance problems.'
        },
        {
            'name': 'Trigonometric Identities',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Learn Pythagorean identities, complementary angles, and reciprocal identities.'
        },
        
        # Probability
        {
            'name': 'Basic Probability',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Understand probability basics, events, and complementary events.'
        },
        {
            'name': 'Probability Distributions',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Study probability distributions, expected value, and variance.'
        },
        {
            'name': 'Conditional Probability',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Learn conditional probability, independence, and Bayes theorem.'
        },
    ]
    
    for ch in chapters:
        Chapter.objects.create(**ch)
    
    print(f"✓ Created {len(chapters)} sample chapters for Class 10")
    print("  Subjects: Algebra (3), Geometry (3), Trigonometry (3), Probability (3)")


def create_sample_questions():
    print("=" * 60)
    print("Online Math Learning System - Quick Setup")
    print("=" * 60)
    
    try:
        create_admin()
        create_sample_chapters()
        create_sample_questions()
        
        print("\n" + "=" * 60)
        print("Setup Complete! 🎉")
        print("=" * 60)
        print("\nYou can now:")
        print("1. Start the server: python manage.py runserver")
        print("2. Open browser: http://localhost:8000")
        print("3. Login as admin:")
        print("   Email: admin@mathlearning.com")
        print("   Password: admin123")
        print("\nOr register as a student and start taking quizzes!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Created the database: CREATE DATABASE online_math_learning;")
        print("2. Run migrations: python manage.py migrate")
        print("3. MySQL is running on port 3307")


if __name__ == '__main__':
    main()

    
    chapters = [
        # Algebra
        {
            'name': 'Linear Equations',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Learn about linear equations, slope-intercept form, and solving systems of equations.'
        },
        {
            'name': 'Quadratic Equations',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Master quadratic equations, factoring, discriminant, and the quadratic formula.'
        },
        {
            'name': 'Arithmetic Progression',
            'class_level': 10,
            'subject': 'Algebra',
            'description': 'Understand arithmetic sequences, common difference, and sum of terms.'
        },
        
        # Geometry
        {
            'name': 'Triangles',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Study triangle properties, congruence, similarity, and the Pythagorean theorem.'
        },
        {
            'name': 'Circles',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Explore circle properties, tangents, chords, and arc calculations.'
        },
        {
            'name': 'Coordinate Geometry',
            'class_level': 10,
            'subject': 'Geometry',
            'description': 'Learn distance formula, midpoint formula, slope, and area calculations.'
        },
        
        # Trigonometry
        {
            'name': 'Trigonometric Ratios',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Master sine, cosine, tangent, and their reciprocal ratios.'
        },
        {
            'name': 'Heights and Distances',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Apply trigonometry to solve real-world height and distance problems.'
        },
        {
            'name': 'Trigonometric Identities',
            'class_level': 10,
            'subject': 'Trigonometry',
            'description': 'Learn Pythagorean identities, complementary angles, and reciprocal identities.'
        },
        
        # Probability
        {
            'name': 'Basic Probability',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Understand probability basics, events, and complementary events.'
        },
        {
            'name': 'Probability Distributions',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Study probability distributions, expected value, and variance.'
        },
        {
            'name': 'Conditional Probability',
            'class_level': 10,
            'subject': 'Probability',
            'description': 'Learn conditional probability, independence, and Bayes theorem.'
        },
    ]
    
    for ch in chapters:
        Chapter.objects.create(**ch)
    
    print(f"✓ Created {len(chapters)} sample chapters for Class 10")
    print("  Subjects: Algebra (3), Geometry (3), Trigonometry (3), Probability (3)")


def create_sample_questions():
    """Create 5 sample questions for each of the 12 chapters (60 total)"""
    print("\nCreating sample questions...")
    
    # Check if questions already exist
    existing_count = Question.objects.count()
    if existing_count > 0:
        print(f"✓ {existing_count} questions already exist in database")
        return
    
    questions = [
        # ALGEBRA - Linear Equations (5 questions)
        {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Basic Linear Equations',
            'question_text': 'Solve for x: 2x + 5 = 15',
            'option1': 'x = 5',
            'option2': 'x = 10',
            'option3': 'x = 7.5',
            'option4': 'x = 20',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Slope-Intercept Form',
            'question_text': 'What is the slope of the line y = 3x + 2?',
            'option1': '2',
            'option2': '3',
            'option3': '5',
            'option4': '1',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Solving Equations',
            'question_text': 'Solve: 5x - 3 = 2x + 9',
            'option1': 'x = 4',
            'option2': 'x = 3',
            'option3': 'x = 6',
            'option4': 'x = 2',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Y-Intercept',
            'question_text': 'What is the y-intercept of y = 2x - 7?',
            'option1': '2',
            'option2': '-7',
            'option3': '7',
            'option4': '-2',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Linear Equations',
            'concept': 'Parallel Lines',
            'question_text': 'Which line is parallel to y = 4x + 1?',
            'option1': 'y = 4x - 3',
            'option2': 'y = -4x + 1',
            'option3': 'y = 2x + 1',
            'option4': 'y = x + 4',
            'correct_option': 1
        },
        
        # ALGEBRA - Quadratic Equations (5 questions)
        {
            'class_level': 10,
            'chapter': 'Quadratic Equations',
            'concept': 'Standard Form',
            'question_text': 'What is the standard form of a quadratic equation?',
            'option1': 'y = mx + b',
            'option2': 'ax² + bx + c = 0',
            'option3': 'a² + b² = c²',
            'option4': 'x = -b/2a',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Quadratic Equations',
            'concept': 'Factoring',
            'question_text': 'Factor: x² + 5x + 6',
            'option1': '(x + 2)(x + 3)',
            'option2': '(x + 1)(x + 6)',
            'option3': '(x - 2)(x - 3)',
            'option4': '(x + 5)(x + 1)',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Quadratic Equations',
            'concept': 'Discriminant',
            'question_text': 'For ax² + bx + c = 0, what is the discriminant?',
            'option1': 'b² - 4ac',
            'option2': '-b ± √(b² - 4ac)',
            'option3': 'b² + 4ac',
            'option4': '4ac - b²',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Quadratic Equations',
            'concept': 'Roots',
            'question_text': 'If the discriminant is negative, the roots are:',
            'option1': 'Real and equal',
            'option2': 'Real and unequal',
            'option3': 'Imaginary',
            'option4': 'Zero',
            'correct_option': 3
        },
        {
            'class_level': 10,
            'chapter': 'Quadratic Equations',
            'concept': 'Quadratic Formula',
            'question_text': 'Solve x² - 4x + 4 = 0 using factoring',
            'option1': 'x = 2',
            'option2': 'x = 4',
            'option3': 'x = -2',
            'option4': 'x = 1',
            'correct_option': 1
        },
        
        # ALGEBRA - Arithmetic Progression (5 questions)
        {
            'class_level': 10,
            'chapter': 'Arithmetic Progression',
            'concept': 'Common Difference',
            'question_text': 'In the AP 2, 5, 8, 11..., what is the common difference?',
            'option1': '2',
            'option2': '3',
            'option3': '5',
            'option4': '1',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Arithmetic Progression',
            'concept': 'nth Term',
            'question_text': 'What is the 10th term of AP: 3, 7, 11, 15...?',
            'option1': '39',
            'option2': '43',
            'option3': '35',
            'option4': '47',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Arithmetic Progression',
            'concept': 'Sum of n terms',
            'question_text': 'Sum of first 10 natural numbers is:',
            'option1': '45',
            'option2': '55',
            'option3': '50',
            'option4': '60',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Arithmetic Progression',
            'concept': 'General Term Formula',
            'question_text': 'The formula for nth term of AP is:',
            'option1': 'a + nd',
            'option2': 'a + (n-1)d',
            'option3': 'a + (n+1)d',
            'option4': 'an + d',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Arithmetic Progression',
            'concept': 'Finding Terms',
            'question_text': 'If a = 5 and d = 3, what is the 5th term?',
            'option1': '17',
            'option2': '20',
            'option3': '15',
            'option4': '18',
            'correct_option': 1
        },
        
        # GEOMETRY - Triangles (5 questions)
        {
            'class_level': 10,
            'chapter': 'Triangles',
            'concept': 'Angle Sum Property',
            'question_text': 'What is the sum of angles in a triangle?',
            'option1': '90°',
            'option2': '180°',
            'option3': '360°',
            'option4': '270°',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Triangles',
            'concept': 'Pythagorean Theorem',
            'question_text': 'In a right triangle, if a = 3 and b = 4, what is c?',
            'option1': '5',
            'option2': '7',
            'option3': '6',
            'option4': '8',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Triangles',
            'concept': 'Congruence',
            'question_text': 'Which is NOT a congruence criterion?',
            'option1': 'SSS',
            'option2': 'SAS',
            'option3': 'AAA',
            'option4': 'RHS',
            'correct_option': 3
        },
        {
            'class_level': 10,
            'chapter': 'Triangles',
            'concept': 'Area Formula',
            'question_text': 'Area of triangle with base 10 cm and height 6 cm is:',
            'option1': '60 cm²',
            'option2': '30 cm²',
            'option3': '16 cm²',
            'option4': '20 cm²',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Triangles',
            'concept': 'Similarity',
            'question_text': 'If two triangles are similar, their corresponding angles are:',
            'option1': 'Supplementary',
            'option2': 'Complementary',
            'option3': 'Equal',
            'option4': 'Different',
            'correct_option': 3
        },
        
        # GEOMETRY - Circles (5 questions)
        {
            'class_level': 10,
            'chapter': 'Circles',
            'concept': 'Circumference',
            'question_text': 'Circumference of a circle with radius 7 cm is: (π = 22/7)',
            'option1': '44 cm',
            'option2': '22 cm',
            'option3': '14 cm',
            'option4': '28 cm',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Circles',
            'concept': 'Area',
            'question_text': 'Area of circle with diameter 14 cm is: (π = 22/7)',
            'option1': '154 cm²',
            'option2': '308 cm²',
            'option3': '44 cm²',
            'option4': '196 cm²',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Circles',
            'concept': 'Tangent Property',
            'question_text': 'A tangent to a circle is _____ to the radius at point of contact',
            'option1': 'Parallel',
            'option2': 'Perpendicular',
            'option3': 'Equal',
            'option4': 'Opposite',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Circles',
            'concept': 'Chord Property',
            'question_text': 'Perpendicular from center to a chord _____ the chord',
            'option1': 'Doubles',
            'option2': 'Bisects',
            'option3': 'Triples',
            'option4': 'Extends',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Circles',
            'concept': 'Arc Length',
            'question_text': 'If radius is 7 cm and angle is 90°, arc length is:',
            'option1': '11 cm',
            'option2': '22 cm',
            'option3': '7 cm',
            'option4': '14 cm',
            'correct_option': 1
        },
        
        # GEOMETRY - Coordinate Geometry (5 questions)
        {
            'class_level': 10,
            'chapter': 'Coordinate Geometry',
            'concept': 'Distance Formula',
            'question_text': 'Distance between (0,0) and (3,4) is:',
            'option1': '5',
            'option2': '7',
            'option3': '6',
            'option4': '4',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Coordinate Geometry',
            'concept': 'Midpoint Formula',
            'question_text': 'Midpoint of (2,4) and (6,8) is:',
            'option1': '(4,6)',
            'option2': '(8,12)',
            'option3': '(3,5)',
            'option4': '(4,4)',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Coordinate Geometry',
            'concept': 'Slope',
            'question_text': 'Slope of line passing through (1,2) and (3,6) is:',
            'option1': '1',
            'option2': '2',
            'option3': '3',
            'option4': '4',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Coordinate Geometry',
            'concept': 'Section Formula',
            'question_text': 'Point dividing (0,0) and (4,4) in ratio 1:1 is:',
            'option1': '(2,2)',
            'option2': '(1,1)',
            'option3': '(3,3)',
            'option4': '(4,4)',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Coordinate Geometry',
            'concept': 'Area of Triangle',
            'question_text': 'Area of triangle with vertices (0,0), (4,0), (0,3) is:',
            'option1': '6',
            'option2': '12',
            'option3': '8',
            'option4': '10',
            'correct_option': 1
        },
        
        # TRIGONOMETRY - Trigonometric Ratios (5 questions)
        {
            'class_level': 10,
            'chapter': 'Trigonometric Ratios',
            'concept': 'Basic Ratios',
            'question_text': 'sin 30° equals:',
            'option1': '1/2',
            'option2': '√3/2',
            'option3': '1',
            'option4': '0',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Ratios',
            'concept': 'Complementary Angles',
            'question_text': 'cos 60° equals:',
            'option1': '√3/2',
            'option2': '1/2',
            'option3': '1',
            'option4': '0',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Ratios',
            'concept': 'Tangent',
            'question_text': 'tan 45° equals:',
            'option1': '0',
            'option2': '1',
            'option3': '√3',
            'option4': '1/√3',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Ratios',
            'concept': 'Reciprocal Ratios',
            'question_text': 'cosec 90° equals:',
            'option1': '0',
            'option2': '1',
            'option3': '∞',
            'option4': 'undefined',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Ratios',
            'concept': 'Pythagorean Identity',
            'question_text': 'sin²θ + cos²θ equals:',
            'option1': '0',
            'option2': '1',
            'option3': '2',
            'option4': 'tan²θ',
            'correct_option': 2
        },
        
        # TRIGONOMETRY - Heights and Distances (5 questions)
        {
            'class_level': 10,
            'chapter': 'Heights and Distances',
            'concept': 'Angle of Elevation',
            'question_text': 'Angle of elevation is measured from:',
            'option1': 'Horizontal upward',
            'option2': 'Horizontal downward',
            'option3': 'Vertical upward',
            'option4': 'Vertical downward',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Heights and Distances',
            'concept': 'Height Calculation',
            'question_text': 'If angle of elevation is 45° and distance is 10m, height is:',
            'option1': '10 m',
            'option2': '20 m',
            'option3': '5 m',
            'option4': '10√2 m',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Heights and Distances',
            'concept': 'Angle of Depression',
            'question_text': 'Angle of depression is measured from:',
            'option1': 'Horizontal upward',
            'option2': 'Horizontal downward',
            'option3': 'Vertical upward',
            'option4': 'Vertical downward',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Heights and Distances',
            'concept': 'Distance Calculation',
            'question_text': 'If height is 20m and angle is 30°, distance is approximately:',
            'option1': '34.6 m',
            'option2': '20 m',
            'option3': '40 m',
            'option4': '10 m',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Heights and Distances',
            'concept': 'Applications',
            'question_text': 'tan θ in height-distance problems represents:',
            'option1': 'distance/height',
            'option2': 'height/distance',
            'option3': 'height × distance',
            'option4': 'height + distance',
            'correct_option': 2
        },
        
        # TRIGONOMETRY - Trigonometric Identities (5 questions)
        {
            'class_level': 10,
            'chapter': 'Trigonometric Identities',
            'concept': 'Pythagorean Identity',
            'question_text': '1 + tan²θ equals:',
            'option1': 'sec²θ',
            'option2': 'cosec²θ',
            'option3': 'cot²θ',
            'option4': 'sin²θ',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Identities',
            'concept': 'Complementary Angles',
            'question_text': 'sin(90° - θ) equals:',
            'option1': 'sin θ',
            'option2': 'cos θ',
            'option3': 'tan θ',
            'option4': '-sin θ',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Identities',
            'concept': 'Reciprocal Identity',
            'question_text': 'sec θ equals:',
            'option1': '1/sin θ',
            'option2': '1/cos θ',
            'option3': '1/tan θ',
            'option4': 'cos θ',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Identities',
            'concept': 'Quotient Identity',
            'question_text': 'tan θ equals:',
            'option1': 'cos θ/sin θ',
            'option2': 'sin θ/cos θ',
            'option3': '1/sin θ',
            'option4': '1/cos θ',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Trigonometric Identities',
            'concept': 'Pythagorean Identity',
            'question_text': '1 + cot²θ equals:',
            'option1': 'sec²θ',
            'option2': 'cosec²θ',
            'option3': 'tan²θ',
            'option4': 'cos²θ',
            'correct_option': 2
        },
        
        # PROBABILITY - Basic Probability (5 questions)
        {
            'class_level': 10,
            'chapter': 'Basic Probability',
            'concept': 'Definition',
            'question_text': 'Probability of an impossible event is:',
            'option1': '0',
            'option2': '1',
            'option3': '0.5',
            'option4': 'undefined',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Basic Probability',
            'concept': 'Certain Event',
            'question_text': 'Probability of a certain event is:',
            'option1': '0',
            'option2': '1',
            'option3': '0.5',
            'option4': 'undefined',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Basic Probability',
            'concept': 'Coin Toss',
            'question_text': 'Probability of getting heads in a fair coin toss is:',
            'option1': '1/4',
            'option2': '1/2',
            'option3': '1',
            'option4': '0',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Basic Probability',
            'concept': 'Dice Roll',
            'question_text': 'Probability of getting 6 on a fair die is:',
            'option1': '1/2',
            'option2': '1/3',
            'option3': '1/6',
            'option4': '1/12',
            'correct_option': 3
        },
        {
            'class_level': 10,
            'chapter': 'Basic Probability',
            'concept': 'Complementary Events',
            'question_text': 'If P(E) = 0.3, then P(not E) is:',
            'option1': '0.3',
            'option2': '0.7',
            'option3': '1',
            'option4': '0',
            'correct_option': 2
        },
        
        # PROBABILITY - Probability Distributions (5 questions)
        {
            'class_level': 10,
            'chapter': 'Probability Distributions',
            'concept': 'Sum of Probabilities',
            'question_text': 'Sum of all probabilities in a distribution equals:',
            'option1': '0',
            'option2': '1',
            'option3': '0.5',
            'option4': 'varies',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Probability Distributions',
            'concept': 'Expected Value',
            'question_text': 'Expected value is also called:',
            'option1': 'Mode',
            'option2': 'Median',
            'option3': 'Mean',
            'option4': 'Range',
            'correct_option': 3
        },
        {
            'class_level': 10,
            'chapter': 'Probability Distributions',
            'concept': 'Variance',
            'question_text': 'Variance measures:',
            'option1': 'Central tendency',
            'option2': 'Spread',
            'option3': 'Probability',
            'option4': 'Frequency',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Probability Distributions',
            'concept': 'Random Variable',
            'question_text': 'A random variable can take:',
            'option1': 'Only one value',
            'option2': 'Multiple values',
            'option3': 'No values',
            'option4': 'Negative values only',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Probability Distributions',
            'concept': 'Binomial Distribution',
            'question_text': 'Binomial distribution applies to:',
            'option1': 'Single trial',
            'option2': 'Repeated independent trials',
            'option3': 'Dependent events',
            'option4': 'Continuous data',
            'correct_option': 2
        },
        
        # PROBABILITY - Conditional Probability (5 questions)
        {
            'class_level': 10,
            'chapter': 'Conditional Probability',
            'concept': 'Definition',
            'question_text': 'P(A|B) represents:',
            'option1': 'P(A) and P(B)',
            'option2': 'P(A) given P(B)',
            'option3': 'P(A) or P(B)',
            'option4': 'P(A) times P(B)',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Conditional Probability',
            'concept': 'Formula',
            'question_text': 'P(A|B) equals:',
            'option1': 'P(A and B) / P(B)',
            'option2': 'P(A) / P(B)',
            'option3': 'P(A) × P(B)',
            'option4': 'P(A) + P(B)',
            'correct_option': 1
        },
        {
            'class_level': 10,
            'chapter': 'Conditional Probability',
            'concept': 'Independence',
            'question_text': 'If A and B are independent, P(A|B) equals:',
            'option1': 'P(B)',
            'option2': 'P(A)',
            'option3': '0',
            'option4': '1',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Conditional Probability',
            'concept': 'Multiplication Rule',
            'question_text': 'P(A and B) equals:',
            'option1': 'P(A) + P(B)',
            'option2': 'P(A|B) × P(B)',
            'option3': 'P(A) - P(B)',
            'option4': 'P(A) / P(B)',
            'correct_option': 2
        },
        {
            'class_level': 10,
            'chapter': 'Conditional Probability',
            'concept': 'Bayes Theorem',
            'question_text': 'Bayes theorem is used to find:',
            'option1': 'Forward probability',
            'option2': 'Reverse probability',
            'option3': 'Total probability',
            'option4': 'Joint probability',
            'correct_option': 2
        },
    ]
    
    for q in questions:
        Question.objects.create(**q)
    
    print(f"✓ Created {len(questions)} sample questions")
    print("  12 chapters × 5 questions each = 60 total questions")
    print("  Chapters covered:")
    print("    - Algebra: Linear Equations, Quadratic Equations, Arithmetic Progression")
    print("    - Geometry: Triangles, Circles, Coordinate Geometry")
    print("    - Trigonometry: Trigonometric Ratios, Heights and Distances, Trigonometric Identities")
    print("    - Probability: Basic Probability, Probability Distributions, Conditional Probability")

    for q in questions:
        Question.objects.create(**q)
    
    print(f"✓ Created {len(questions)} sample questions")
    print("  12 chapters × 5 questions each = 60 total questions")
    print("  Chapters covered:")
    print("    - Algebra: Linear Equations, Quadratic Equations, Arithmetic Progression")
    print("    - Geometry: Triangles, Circles, Coordinate Geometry")
    print("    - Trigonometry: Trigonometric Ratios, Heights and Distances, Trigonometric Identities")
    print("    - Probability: Basic Probability, Probability Distributions, Conditional Probability")


def main():
    print("=" * 60)
    print("Online Math Learning System - Quick Setup")
    print("=" * 60)
    
    try:
        create_admin()
        create_sample_chapters()
        create_sample_questions()
        
        print("\n" + "=" * 60)
        print("Setup Complete! 🎉")
        print("=" * 60)
        print("\nYou can now:")
        print("1. Start the server: python manage.py runserver")
        print("2. Open browser: http://localhost:8000")
        print("3. Login as admin:")
        print("   Email: admin@mathlearning.com")
        print("   Password: admin123")
        print("\nOr register as a student and start taking quizzes!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Created the database: CREATE DATABASE online_math_learning;")
        print("2. Run migrations: python manage.py migrate")
        print("3. MySQL is running on port 3307")


if __name__ == '__main__':
    main()
