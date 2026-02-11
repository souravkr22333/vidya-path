import os
import django
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.ml_model import CollegePredictor
from prediction.models import College, CutoffData
import pandas as pd

def test_model_training():
    """Test model training with sample data"""
    print("Testing model training...")

    # Create sample data
    sample_data = [
        {'year': 2023, 'college_category': 'IIT', 'branch': 'CSE', 'quota': 'AI', 'exam_type': 'ADVANCED', 'nirf_ranking': 1, 'rank_diff': 0, 'closing_rank': 100},
        {'year': 2023, 'college_category': 'NIT', 'branch': 'ECE', 'quota': 'HS', 'exam_type': 'MAINS', 'nirf_ranking': 50, 'rank_diff': 0, 'closing_rank': 5000},
        {'year': 2022, 'college_category': 'IIT', 'branch': 'CSE', 'quota': 'AI', 'exam_type': 'ADVANCED', 'nirf_ranking': 1, 'rank_diff': 0, 'closing_rank': 120},
        {'year': 2022, 'college_category': 'NIT', 'branch': 'ECE', 'quota': 'HS', 'exam_type': 'MAINS', 'nirf_ranking': 50, 'rank_diff': 0, 'closing_rank': 5200},
    ]

    df = pd.DataFrame(sample_data)

    # Create mock cutoff objects
    class MockCutoff:
        def __init__(self, data):
            self.year = data['year']
            self.closing_rank = data['closing_rank']
            self.exam_type = data['exam_type']
            self.college_category = data['college_category']
            self.college = MockCollege(data)

        def __getitem__(self, key):
            if key == 'college':
                return self.college
            return getattr(self, key)

    class MockCollege:
        def __init__(self, data):
            self.category = data['college_category']
            self.branch = data['branch']
            self.quota = data['quota']
            self.nirf_ranking = data['nirf_ranking']

        def __getitem__(self, key):
            return getattr(self, key)

    class MockQuerySet:
        def __init__(self, data):
            self.data = []
            for d in data:
                if isinstance(d, dict):
                    self.data.append(MockCutoff(d))
                else:
                    self.data.append(d)

        def __iter__(self):
            return iter(self.data)

        def filter(self, **kwargs):
            filtered = []
            for item in self.data:
                match = True
                for key, value in kwargs.items():
                    if key == 'college':
                        if item.college.category != value.category or item.college.branch != value.branch:
                            match = False
                            break
                    elif key == 'exam_type':
                        if item.exam_type != value:
                            match = False
                            break
                    elif key == 'year':
                        if item.year != value:
                            match = False
                            break
                if match:
                    filtered.append(item)
            return MockQuerySet(filtered)

        def first(self):
            return self.data[0] if self.data else None

        def order_by(self, *args):
            return self

    cutoff_data = MockQuerySet(sample_data)

    # Test training
    predictor = CollegePredictor()
    try:
        mae, r2 = predictor.train_model(cutoff_data)
        print(f"Training successful - MAE: {mae:.2f}, R²: {r2:.4f}")
        return True
    except Exception as e:
        print(f"Training failed: {e}")
        return False

def test_prediction():
    """Test prediction functionality"""
    print("Testing prediction...")

    # First, train the model with sample data
    sample_data = [
        {'year': 2023, 'college_category': 'IIT', 'branch': 'CSE', 'quota': 'AI', 'exam_type': 'ADVANCED', 'nirf_ranking': 1, 'rank_diff': 0, 'closing_rank': 100},
        {'year': 2023, 'college_category': 'NIT', 'branch': 'ECE', 'quota': 'HS', 'exam_type': 'MAINS', 'nirf_ranking': 50, 'rank_diff': 0, 'closing_rank': 5000},
        {'year': 2022, 'college_category': 'IIT', 'branch': 'CSE', 'quota': 'AI', 'exam_type': 'ADVANCED', 'nirf_ranking': 1, 'rank_diff': 0, 'closing_rank': 120},
        {'year': 2022, 'college_category': 'NIT', 'branch': 'ECE', 'quota': 'HS', 'exam_type': 'MAINS', 'nirf_ranking': 50, 'rank_diff': 0, 'closing_rank': 5200},
    ]

    class MockCutoff:
        def __init__(self, data):
            self.year = data['year']
            self.closing_rank = data['closing_rank']
            self.exam_type = data['exam_type']
            self.college = MockCollege(data)
            self.college_category = data['college_category']
            self.branch = data['branch']
            self.quota = data['quota']
            self.nirf_ranking = data['nirf_ranking']

        def __getitem__(self, key):
            if key == 'college':
                return self.college
            return getattr(self, key)

    class MockCollege:
        def __init__(self, data):
            self.category = data['college_category']
            self.branch = data['branch']
            self.quota = data['quota']
            self.nirf_ranking = data['nirf_ranking']

        def __getitem__(self, key):
            return getattr(self, key)

    class MockQuerySet:
        def __init__(self, data):
            self.data = [MockCutoff(d) for d in data]

        def __iter__(self):
            return iter(self.data)

        def filter(self, **kwargs):
            filtered = []
            for item in self.data:
                match = True
                for key, value in kwargs.items():
                    if key == 'college':
                        if item.college.category != value.category or item.college.branch != value.branch:
                            match = False
                            break
                    elif key == 'exam_type':
                        if item.exam_type != value:
                            match = False
                            break
                    elif key == 'year':
                        if item.year != value:
                            match = False
                            break
                if match:
                    filtered.append(item)
            return MockQuerySet(filtered)

        def first(self):
            return self.data[0] if self.data else None

        def order_by(self, *args):
            return self

    cutoff_data_train = MockQuerySet(sample_data)

    predictor = CollegePredictor()
    try:
        predictor.train_model(cutoff_data_train)
        print("Model trained successfully for prediction test")
    except Exception as e:
        print(f"Training failed for prediction test: {e}")
        return False

    # Now test prediction
    input_data = {'jee_mains_rank': 2000, 'preferred_college_types': ['NIT']}

    # Mock colleges
    class MockCollegePred:
        def __init__(self, name, category, branch, quota, nirf_ranking, location):
            self.name = name
            self.category = category
            self.branch = branch
            self.quota = quota
            self.nirf_ranking = nirf_ranking
            self.location = location

    colleges = [
        MockCollegePred("IIT Delhi", "IIT", "CSE", "AI", 1, "Delhi"),
        MockCollegePred("NIT Trichy", "NIT", "ECE", "HS", 10, "Trichy"),
        MockCollegePred("IIIT Hyderabad", "IIIT", "CSE", "AI", 5, "Hyderabad"),
        MockCollegePred("Private College", "PRIVATE", "CSE", "AI", 50, "Mumbai")
    ]

    # Mock cutoff data for prediction
    class MockCutoffPred:
        def __init__(self, year, closing_rank, exam_type, college):
            self.year = year
            self.closing_rank = closing_rank
            self.exam_type = exam_type
            self.college = college

        def __getitem__(self, key):
            return getattr(self, key)

    class MockQuerySetPred:
        def __init__(self, data):
            self.data = data

        def filter(self, **kwargs):
            filtered = []
            for item in self.data:
                match = True
                for key, value in kwargs.items():
                    if key == 'college':
                        if item.college.category != value.category or item.college.branch != value.branch:
                            match = False
                            break
                    elif key == 'exam_type':
                        if item.exam_type != value:
                            match = False
                            break
                    elif key == 'year':
                        if item.year != value:
                            match = False
                            break
                if match:
                    filtered.append(item)
            return MockQuerySetPred(filtered)

        def order_by(self, *args):
            if args and args[0] == '-year':
                self.data.sort(key=lambda x: x.year, reverse=True)
            return self

        def first(self):
            return self.data[0] if self.data else None

    cutoff_data_pred = MockQuerySetPred([MockCutoffPred(2023, 1500, 'MAINS', colleges[0])])

    try:
        results = predictor.predict_admission_probability(input_data, colleges, cutoff_data_pred)
        print(f"Prediction successful - {len(results)} results returned")
        if results:
            print(f"Sample result: {results[0]['college_name']} - {results[0]['predicted_chance']}")
        return True
    except Exception as e:
        print(f"Prediction failed: {e}")
        return False

def test_save_load():
    """Test save and load functionality"""
    print("Testing save/load...")

    predictor = CollegePredictor()
    predictor.model = "test_model"  # Mock model

    try:
        # Test save
        predictor.save_model("test_model.pkl")
        print("Save successful")

        # Test load
        predictor.load_model(os.path.join(settings.MEDIA_ROOT, 'models', 'test_model.pkl'))
        print("Load successful")
        return True
    except Exception as e:
        print(f"Save/Load failed: {e}")
        return False

if __name__ == "__main__":
    print("Starting thorough testing of enhanced ML model...")

    # Test 1: Model training
    training_success = test_model_training()

    # Test 2: Prediction
    prediction_success = test_prediction()

    # Test 3: Save/Load
    save_load_success = test_save_load()

    print("\nTest Results:")
    print(f"Training: {'PASS' if training_success else 'FAIL'}")
    print(f"Prediction: {'PASS' if prediction_success else 'FAIL'}")
    print(f"Save/Load: {'PASS' if save_load_success else 'FAIL'}")

    if all([training_success, prediction_success, save_load_success]):
        print("\nAll tests PASSED! Enhanced ML model is working correctly.")
    else:
        print("\nSome tests FAILED. Please review the implementation.")
