from django.db import models
from django.contrib.auth.models import User



class AssessmentSession(models.Model):
    """Stores individual assessment sessions"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Score results for each stream
    pcm_score = models.FloatField(default=0)
    pcb_score = models.FloatField(default=0)
    commerce_score = models.FloatField(default=0)
    arts_score = models.FloatField(default=0)
    
    # Assessment breakdown
    aptitude_score = models.FloatField(default=0)
    interest_score = models.FloatField(default=0)
    personality_score = models.FloatField(default=0)
    
    # Recommendation
    recommended_stream = models.CharField(max_length=50, blank=True)
    confidence_percentage = models.FloatField(default=0)
    
    class Meta:
        db_table = 'assessment_sessions'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Assessment {self.id} - {self.recommended_stream or 'In Progress'}"


class AssessmentQuestion(models.Model):
    """Stores assessment questions for aptitude, interest, and personality"""
    
    SECTION_CHOICES = [
        ('APTITUDE', 'Aptitude'),
        ('INTEREST', 'Interest'),
        ('PERSONALITY', 'Personality'),
    ]
    
    STREAM_CHOICES = [
        ('PCM', 'PCM (Physics, Chemistry, Math)'),
        ('PCB', 'PCB (Physics, Chemistry, Biology)'),
        ('COMMERCE', 'Commerce'),
        ('ARTS', 'Arts'),
    ]
    
    section = models.CharField(max_length=20, choices=SECTION_CHOICES)
    question_number = models.IntegerField()
    question_text = models.TextField()
    
    # Answer options
    option_a = models.CharField(max_length=255)
    option_b = models.CharField(max_length=255)
    option_c = models.CharField(max_length=255)
    option_d = models.CharField(max_length=255)
    
    # Score mapping: which stream each option favors
    # Format: {'A': 'PCM', 'B': 'PCB', ...} or weighted scores
    option_a_streams = models.JSONField(default=dict)  # e.g., {"PCM": 3, "PCB": 1}
    option_b_streams = models.JSONField(default=dict)
    option_c_streams = models.JSONField(default=dict)
    option_d_streams = models.JSONField(default=dict)
    
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'assessment_questions'
        unique_together = ['section', 'question_number']
        ordering = ['section', 'question_number']
    
    def __str__(self):
        return f"{self.section} Q{self.question_number}: {self.question_text[:50]}..."


class AssessmentResponse(models.Model):
    """Stores user responses to assessment questions"""
    session = models.ForeignKey(AssessmentSession, on_delete=models.CASCADE, related_name='responses')
    question = models.ForeignKey(AssessmentQuestion, on_delete=models.CASCADE)
    selected_option = models.CharField(max_length=1)  # A, B, C, or D
    selected_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'assessment_responses'
    
    def __str__(self):
        return f"Session {self.session.id} - Q{self.question.question_number}: {self.selected_option}"

