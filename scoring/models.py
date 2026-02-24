from django.db import models
from authentication.models import User


class Score(models.Model):
    """
    Score model to store quiz results
    
    Fields:
    - user: Foreign key to User (CASCADE delete)
    - chapter: Name of the chapter
    - score: Total marks scored
    - time_taken: Time taken in seconds
    - date: Timestamp of quiz completion
    
    Validates: Requirements 16.3
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    chapter = models.CharField(max_length=255)
    score = models.IntegerField()
    time_taken = models.IntegerField()  # In seconds
    date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'scoring_score'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['date']),
        ]
    
    def __str__(self):
        return f"{self.user.full_name} - {self.chapter} - {self.score}"
