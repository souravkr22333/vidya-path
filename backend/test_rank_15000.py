import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.views import PredictCollegesView
from prediction.models import College, CutoffData

# Check what categories exist
categories = College.objects.values_list('category', flat=True).distinct()
print(f'Available categories: {list(categories)}')

# Test the prediction for rank 15000, all college types
input_data = {'jee_mains_rank': 15000, 'preferred_college_types': []}

# Get colleges and cutoff data
colleges = College.objects.filter(category='NIT')
cutoff_data = CutoffData.objects.all()

print(f'Found {colleges.count()} NIT colleges')
print(f'Found {cutoff_data.count()} cutoff records')

# If no NIT colleges, try all colleges
if colleges.count() == 0:
    print("No NIT colleges found, trying all colleges...")
    colleges = College.objects.all()
    print(f'Found {colleges.count()} total colleges')

# Create view instance
view = PredictCollegesView()

# Test the prediction
results = view.predict_admission_chances(input_data, colleges, cutoff_data)

print(f'Number of results: {len(results)}')
if results:
    print('Sample results:')
    for i, result in enumerate(results[:5]):
        print(f'{i+1}. {result["college_name"]} - {result["predicted_chance"]} ({result["prediction_confidence"]}) - Cutoff: {result["current_cutoff"]}')
else:
    print('No results found')
