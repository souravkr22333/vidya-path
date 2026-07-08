import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.models import College, CutoffData

# Find NIT Trichy
college = College.objects.filter(name__icontains='NIT Trichy').first()
if college:
    print(f"College: {college.name}, Branch: {college.branch}")
    
    # Get all cutoffs for NIT Trichy
    cutoffs = CutoffData.objects.filter(college=college).order_by('category', '-year')
    print(f"\nAll cutoffs for NIT Trichy:")
    for c in cutoffs:
        print(f"  Category: {c.category}, Year: {c.year}, Exam: {c.exam_type}, Rank: {c.closing_rank}")
    
    # Get latest cutoffs by category
    print(f"\nLatest cutoffs by category:")
    for cat in ['GEN', 'OBC', 'SC', 'ST', 'EWS', 'PwD']:
        latest = CutoffData.objects.filter(college=college, category=cat, exam_type='MAINS').order_by('-year').first()
        if latest:
            print(f"  {cat}: {latest.closing_rank}")
else:
    print("NIT Trichy not found")

