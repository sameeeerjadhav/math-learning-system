"""
Script to clean up all chapters from the database
This allows the admin to start fresh and add only the chapters they want

Run with: python cleanup_chapters.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from quiz.models import Chapter, Question

def cleanup_chapters():
    """Remove all chapters and questions from database"""
    print("=" * 60)
    print("DATABASE CLEANUP")
    print("=" * 60)
    
    # Count current data
    chapter_count = Chapter.objects.count()
    question_count = Question.objects.count()
    
    print(f"\nCurrent database state:")
    print(f"  Chapters: {chapter_count}")
    print(f"  Questions: {question_count}")
    
    if chapter_count == 0 and question_count == 0:
        print("\n✓ Database is already clean!")
        return
    
    # Ask for confirmation
    print("\n⚠️  WARNING: This will delete ALL chapters and questions!")
    response = input("Are you sure you want to continue? (yes/no): ")
    
    if response.lower() != 'yes':
        print("\n✗ Cleanup cancelled.")
        return
    
    # Delete all questions first (to avoid foreign key issues if any)
    print("\nDeleting questions...")
    Question.objects.all().delete()
    print(f"  ✓ Deleted {question_count} questions")
    
    # Delete all chapters
    print("\nDeleting chapters...")
    Chapter.objects.all().delete()
    print(f"  ✓ Deleted {chapter_count} chapters")
    
    print("\n" + "=" * 60)
    print("✓ DATABASE CLEANED SUCCESSFULLY!")
    print("=" * 60)
    print("\nThe admin can now add chapters via:")
    print("  http://127.0.0.1:8000/admin-panel/chapters/create/")
    print("\nAnd add questions via:")
    print("  http://127.0.0.1:8000/admin-panel/questions/create/")

if __name__ == '__main__':
    cleanup_chapters()
