from django.urls import path
from . import views

urlpatterns = [
    # Get assessment questions
    path('questions/', views.GetAssessmentQuestions.as_view(), name='assessment-questions'),
    
    # Submit assessment and get recommendations
    path('submit/', views.SubmitAssessment.as_view(), name='submit-assessment'),
    
    # Get specific assessment result
    path('results/<int:session_id>/', views.GetAssessmentResult.as_view(), name='assessment-result'),
    
    # Get latest assessment result by session_id
    path('latest/<int:session_id>/', views.GetLatestAssessmentResult.as_view(), name='latest-assessment-result'),
    
    # Get assessment result for authenticated user
    path('user-result/', views.GetUserAssessmentResult.as_view(), name='user-assessment-result'),
    
    # Seed questions (admin endpoint)
    path('seed/', views.SeedQuestions.as_view(), name='seed-questions'),
]

