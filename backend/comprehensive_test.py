import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from prediction.views import PredictCollegesView
from prediction.models import College, CutoffData

def test_prediction_scenario(rank, college_types, description):
    """Test a specific prediction scenario"""
    print(f"\n=== Testing: {description} ===")
    print(f"Rank: {rank}, College Types: {college_types}")

    # category not provided by original script; defaulting to GEN in backend.
    # Explicitly set GEN to match cutoff category choice defaults.
    input_data = {
        'jee_mains_rank': rank,
        'preferred_college_types': college_types,
        'category': 'GEN'
    }


    colleges = College.objects.all()
    cutoff_data = CutoffData.objects.all()

    view = PredictCollegesView()
    results = view.predict_admission_chances(input_data, colleges, cutoff_data)

    print(f"Results found: {len(results)}")

    if results:
        # Group by chance level
        chances = {}
        for result in results:
            chance = result['predicted_chance']
            if chance not in chances:
                chances[chance] = []
            chances[chance].append(result['college_name'])

        print("Chance distribution:")
        for chance, colleges_list in chances.items():
            print(f"  {chance}: {len(colleges_list)} colleges")

        # Show top 3 results
        print("Top 3 results:")
        for i, result in enumerate(results[:3]):
            print(f"  {i+1}. {result['college_name']} - {result['predicted_chance']} ({result['prediction_confidence']})")
    else:
        print("No results found!")

    return len(results) > 0

def run_comprehensive_tests():
    """Run comprehensive tests for different scenarios"""
    print("Starting comprehensive prediction testing...")

    test_cases = [
        # High ranks
        (15000, ['NIT'], "High rank (15000) with NIT preference"),
        (20000, [], "Very high rank (20000) with no type preference"),
        (25000, ['IIT'], "Very high rank (25000) with IIT preference"),

        # Medium ranks
        (5000, ['NIT'], "Medium rank (5000) with NIT preference"),
        (8000, ['IIIT'], "Medium-high rank (8000) with IIIT preference"),

        # Low ranks
        (1000, ['IIT'], "Low rank (1000) with IIT preference"),
        (2000, [], "Low-medium rank (2000) with no preference"),

        # Different college types
        (10000, ['PRIVATE'], "Medium rank (10000) with Private college preference"),
        (12000, ['IIT', 'NIT'], "Medium-high rank (12000) with IIT+NIT preference"),

        # Edge cases
        (1, [], "Very low rank (1) - should get best results"),
        (50000, [], "Extremely high rank (50000) - should get low chances"),
    ]

    passed = 0
    total = len(test_cases)


    for rank, college_types, description in test_cases:
        if test_prediction_scenario(rank, college_types, description):
            passed += 1

    print("\n=== Test Summary ===")
    print(f"Passed: {passed}/{total} scenarios")
    print(f"Success Rate: {passed/total*100:.1f}%")

    if passed == total:
        print("✅ All tests passed!")
    else:
        print("Some tests failed")

    return passed == total

if __name__ == "__main__":
    run_comprehensive_tests()
