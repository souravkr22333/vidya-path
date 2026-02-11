import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.views import train_model
from django.test import RequestFactory

# Create a mock request
rf = RequestFactory()
request = rf.post('/api/train-model/')

# Call the train_model function
response = train_model(request)
print(response.data)
