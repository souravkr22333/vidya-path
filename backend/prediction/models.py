from djongo import models
from django.contrib.auth.models import User
from django.db import models

class College(models.Model):
    CATEGORY_CHOICES = [
        ('IIT', 'IIT'),
        ('NIT', 'NIT'),
        ('IIIT', 'IIIT'),
        ('GFTI', 'GFTI'),
        ('STATE', 'State IIT'),
        ('PRIVATE', 'Private'),
    ]

    BRANCH_CHOICES = [
        ('CSE', 'Computer Science Engineering'),
        ('ECE', 'Electronics and Communication Engineering'),
        ('ME', 'Mechanical Engineering'),
        ('EE', 'Electrical Engineering'),
        ('CE', 'Civil Engineering'),
        ('CHE', 'Chemical Engineering'),
        ('AERO', 'Aerospace Engineering'),
        ('BIOTECH', 'Biotechnology'),
        ('CHEM', 'Chemical Engineering'),
        ('MINING', 'Mining Engineering'),
        ('METALLURGY', 'Metallurgical Engineering'),
        ('EARTHQUAKE', 'Earthquake Engineering'),
        ('MATERIALS', 'Materials Science'),
        ('PHARMA', 'Pharmaceutical Engineering'),
        ('BIOMED', 'Biomedical Engineering'),
        ('IT', 'Information Technology'),
        ('ELECTRONICS', 'Electronics and Communication'),
    ]

    name = models.CharField(max_length=200)
    location = models.CharField(max_length=100, blank=True)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES)
    branch = models.CharField(max_length=15, choices=BRANCH_CHOICES)
    quota = models.CharField(max_length=50, default='All India')
    seat_pool = models.CharField(max_length=50, default='Gender Neutral')
    nirf_ranking = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'colleges'

    def __str__(self):
        return f"{self.name} - {self.branch}"

class CutoffData(models.Model):
    CATEGORY_CHOICES = [
        ('GEN', 'General'),
        ('OBC', 'OBC'),
        ('SC', 'SC'),
        ('ST', 'ST'),
        ('EWS', 'EWS'),
        ('PwD', 'PwD'),
    ]

    college = models.ForeignKey(College, on_delete=models.CASCADE, related_name='cutoffs')
    year = models.IntegerField()
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='GEN')
    opening_rank = models.IntegerField(null=True, blank=True)
    closing_rank = models.IntegerField()
    exam_type = models.CharField(max_length=10, choices=[('MAINS', 'JEE Mains'), ('ADVANCED', 'JEE Advanced')])

    class Meta:
        db_table = 'cutoff_data'
        unique_together = ['college', 'year', 'exam_type', 'category']

    def __str__(self):
        return f"{self.college.name} - {self.year} - {self.exam_type} - {self.category}"

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('class_12', 'Class 12'),
        ('counselling', 'Counselling'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    image = models.ImageField(upload_to='profiles/', blank=True, null=True)

    class Meta:
        db_table = 'user_profiles'

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"

class PredictionModel(models.Model):
    name = models.CharField(max_length=100)
    model_file = models.FileField(upload_to='models/')
    accuracy = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=False)

    class Meta:
        db_table = 'prediction_models'

    def __str__(self):
        return self.name
