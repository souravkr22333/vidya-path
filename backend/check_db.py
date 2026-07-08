import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.models import CutoffData

print('Total cutoffs:', CutoffData.objects.count())
print('Categories:', list(CutoffData.objects.values_list('category', flat=True).distinct()))

# Show sample
print('\nSample cutoffs:')
for c in CutoffData.objects.all()[:5]:
    print(f"College: {c.college.name}, Category: {c.category}, Year: {c.year}, Rank: {c.closing_rank}")

