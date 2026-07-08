from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.db.models import Q
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from knox.models import AuthToken
from knox.views import LoginView as KnoxLoginView
from .models import College, CutoffData
from .serializers import (
    CollegeSerializer,
    CutoffDataSerializer,
    PredictionInputSerializer,
    PredictionResultSerializer,
    FullProfileSerializer
)
from .models import College, CutoffData, UserProfile
from .ml_model import CollegePredictor
import json

class CollegeListView(APIView):
    def get(self, request):
        colleges = College.objects.all()
        serializer = CollegeSerializer(colleges, many=True)
        return Response(serializer.data)

class CutoffDataView(APIView):
    def get(self, request):
        college_id = request.GET.get('college_id')
        year = request.GET.get('year')
        exam_type = request.GET.get('exam_type')

        cutoffs = CutoffData.objects.all()

        if college_id:
            cutoffs = cutoffs.filter(college_id=college_id)
        if year:
            cutoffs = cutoffs.filter(year=year)
        if exam_type:
            cutoffs = cutoffs.filter(exam_type=exam_type)

        serializer = CutoffDataSerializer(cutoffs, many=True)
        return Response(serializer.data)

class PredictCollegesView(APIView):
    def post(self, request):
        serializer = PredictionInputSerializer(data=request.data)
        if serializer.is_valid():
            input_data = serializer.validated_data

            # Get all colleges
            colleges = College.objects.all()

            # Get cutoff data for prediction
            cutoff_data = CutoffData.objects.all()

            # Use ML model for prediction if available, fallback to rule-based
            try:
                predictor = CollegePredictor()
                predictor.load_model('college_predictor_model.joblib')
                results = predictor.predict_admission_probability(input_data, colleges, cutoff_data)
                # If ML returns empty, fallback to rule-based.
                if not results:
                    results = self.predict_admission_chances(input_data, colleges, cutoff_data)
            except Exception as e:
                print(f"ML model prediction failed: {e}, using rule-based approach")
                results = self.predict_admission_chances(input_data, colleges, cutoff_data)

            return Response(results, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def predict_admission_chances(self, input_data, colleges, cutoff_data):
        """Improved prediction logic based on historical cutoffs and trends"""
        jee_mains_rank = input_data.get('jee_mains_rank')
        jee_advanced_rank = input_data.get('jee_advanced_rank')
        user_category = input_data.get('category', 'GEN')
        
        # Map frontend category to database category
        category_mapping = {
            'GEN': 'GEN',
            'GENERAL': 'GEN',
            'OBC': 'OBC',
            'SC': 'SC',
            'ST': 'ST',
            'EWS': 'EWS',
            'PWD': 'PwD',
            'PwD': 'PwD',
        }
        cutoff_category = category_mapping.get(user_category.upper() if user_category else 'GEN', 'GEN')
        
        preferred_branches = input_data.get('preferred_branches', [])
        preferred_college_types = input_data.get('preferred_college_types', [])

        # Borrow cutoff-bearing categories if requested categories don't exist in DB cutoffs.
        # Current dataset contains only: IIT (ADVANCED) and NIT (MAINS).
        # So map IIIT/PRIVATE -> NIT to avoid empty results.
        if preferred_college_types:
            type_map = {
                'IIIT': 'NIT',
                'PRIVATE': 'NIT',
                'GFTI': 'NIT',
                'STATE': 'NIT',
            }
            preferred_college_types = [type_map.get(t, t) for t in preferred_college_types]


        # Determine which rank to use and which exam_type cutoffs to apply.
        # Your DB diagnostics show:
        # - MAINS cutoffs exist only for NITs
        # - IIT/IIIT/PRIVATE cutoffs exist only for ADVANCED
        # So if user requested college types that have no MAINS cutoffs, switch to ADVANCED.
        if jee_mains_rank:
            rank = jee_mains_rank
            requested_types = set(preferred_college_types or [])
            # if nothing requested, default to MAINS
            exam_type = 'MAINS'
            if requested_types and not cutoff_data.filter(exam_type='MAINS', college__category__in=requested_types).exists():
                exam_type = 'ADVANCED'
        elif jee_advanced_rank:
            rank = jee_advanced_rank
            exam_type = 'ADVANCED'
        else:
            return []





        results = []

        for college in colleges:
            # Filter by preferences
            if preferred_branches and college.branch not in preferred_branches:
                continue
            # Include all college types unless specified
            if preferred_college_types and college.category not in preferred_college_types:
                continue


            # Get cutoff data for this college and exam type.
            # Some datasets may not have rows for the exact category mapping (e.g., GEN vs GENERAL).
            # If category-specific cutoffs are missing, fall back to the broadest available category.
            college_cutoffs = cutoff_data.filter(
                college=college,
                exam_type=exam_type,
                category=cutoff_category
            ).order_by('-year')

            # If there are no cutoffs for the chosen exam_type, try the other exam_type.
            if not college_cutoffs.exists():
                alt_exam_type = 'ADVANCED' if exam_type == 'MAINS' else 'MAINS'
                college_cutoffs = cutoff_data.filter(
                    college=college,
                    exam_type=alt_exam_type,
                    category=cutoff_category
                ).order_by('-year')


            if not college_cutoffs.exists():
                # Fallback order: GEN -> OBC -> SC -> ST -> EWS -> PwD
                fallback_categories = ['GEN', 'OBC', 'SC', 'ST', 'EWS', 'PwD']
                college_cutoffs = cutoff_data.filter(
                    college=college,
                    exam_type=exam_type,
                    category__in=fallback_categories
                ).order_by('-year')

            if not college_cutoffs.exists():
                continue


            # Get latest cutoff (avg cutoff rank)
            latest_cutoff = college_cutoffs.first()

            if not latest_cutoff:
                continue

            cutoff_rank = latest_cutoff.closing_rank

            # Always process colleges, calculate chance based on rank vs cutoff
            rank_ratio = rank / cutoff_rank if cutoff_rank > 0 else 1

            # Get previous cutoff for trend
            previous_cutoff = college_cutoffs.filter(year=latest_cutoff.year-1).first()

            # Analyze trend from previous year
            trend_factor = 1.0
            if previous_cutoff:
                prev_ratio = previous_cutoff.closing_rank / cutoff_rank if cutoff_rank > 0 else 1
                if prev_ratio > 1.05:  # Cutoff increased significantly
                    trend_factor = 1.1
                elif prev_ratio < 0.95:  # Cutoff decreased
                    trend_factor = 0.9

            # Calculate confidence based on rank ratio and trend
            if rank_ratio <= 0.7:
                base_confidence = 0.95
                chance = "Very High"
            elif rank_ratio <= 0.85:
                base_confidence = 0.85
                chance = "High"
            elif rank_ratio <= 1.0:
                base_confidence = 0.7
                chance = "Medium"
            elif rank_ratio <= 1.15:
                base_confidence = 0.4
                chance = "Low"
            elif rank_ratio <= 1.3:
                base_confidence = 0.2
                chance = "Very Low"
            else:
                base_confidence = 0.05
                chance = "Extremely Low"

            # Apply trend adjustment
            confidence = min(1.0, base_confidence * trend_factor)

            # Adjust for college category (IITs are more competitive)
            if college.category == 'IIT':
                confidence *= 0.9
            elif college.category in ['NIT', 'IIIT']:
                confidence *= 1.05
            elif college.category == 'PRIVATE':
                confidence *= 1.1


            results.append({
                'college_name': college.name,
                'branch': college.branch,
                'category': college.category,
                'location': college.location,
                'nirf_ranking': college.nirf_ranking,
                'prediction_confidence': round(confidence, 3),
                'predicted_chance': chance,
                'current_cutoff': cutoff_rank,
                'rank_difference': rank - cutoff_rank,
                'exam_type': exam_type
            })

        # Filter to show only Medium, High, Very High chances
        filtered_results = [r for r in results if r['predicted_chance'] in ['Very High', 'High', 'Medium']]

        # If no good chances, still show some low chance colleges
        if not filtered_results:
            filtered_results = results[:10]

        # If everything is empty for some reason, return what we have (or empty).
        if not filtered_results and not results:
            return []



        # Don't deduplicate - show all college-branch combinations

        # This ensures same college+branch shows same cutoff
        deduplicated_results = filtered_results[:50]

        # Define order for categories and branches to group results
        category_order = {'IIT': 1, 'NIT': 2, 'IIIT': 3, 'GFTI': 4, 'STATE': 5, 'PRIVATE': 6}
        branch_order = {
            'CSE': 1, 'IT': 2, 'ECE': 3, 'EE': 4, 'ME': 5, 'CE': 6, 'CHE': 7,
            'AERO': 8, 'BIOTECH': 9, 'CHEM': 10, 'MINING': 11, 'METALLURGY': 12,
            'EARTHQUAKE': 13, 'MATERIALS': 14, 'PHARMA': 15, 'BIOMED': 16, 'ELECTRONICS': 17
        }

        # Sort by category order, then branch order, then NIRF ranking, then confidence
        deduplicated_results.sort(key=lambda x: (
            category_order.get(x['category'], 99),
            branch_order.get(x['branch'], 99),
            x['nirf_ranking'] or 999,
            -x['prediction_confidence']
        ))
        return deduplicated_results[:20]

    def predict_best_branches(self, input_data, colleges, cutoff_data):
        """Predict the best branches for the given rank"""
        jee_mains_rank = input_data.get('jee_mains_rank')
        jee_advanced_rank = input_data.get('jee_advanced_rank')
        category = input_data.get('category', 'GEN')
        preferred_college_types = input_data.get('preferred_college_types', [])

        # Determine which rank to use
        if jee_advanced_rank:
            rank = jee_advanced_rank
            exam_type = 'ADVANCED'
        elif jee_mains_rank:
            rank = jee_mains_rank
            exam_type = 'MAINS'
        else:
            return []

        # Get all unique branches
        all_branches = colleges.values_list('branch', flat=True).distinct()

        branch_scores = {}

        for branch in all_branches:
            branch_colleges = colleges.filter(branch=branch)

            # Filter by preferred college types if specified
            if preferred_college_types:
                branch_colleges = branch_colleges.filter(category__in=preferred_college_types)

            if not branch_colleges.exists():
                continue

            total_confidence = 0
            college_count = 0
            best_confidence = 0

            for college in branch_colleges:
                # Get cutoff data for this college and exam type
                college_cutoffs = cutoff_data.filter(
                    college=college,
                    exam_type=exam_type
                ).order_by('-year')

                if not college_cutoffs.exists():
                    continue

                # Get latest cutoff
                latest_cutoff = college_cutoffs.first()
                previous_cutoff = college_cutoffs.filter(year=latest_cutoff.year-1).first()

                if not latest_cutoff:
                    continue

                cutoff_rank = latest_cutoff.closing_rank

                # Calculate admission chance based on rank difference and trends
                rank_ratio = rank / cutoff_rank if cutoff_rank > 0 else 1

                # Analyze trend from previous year
                trend_factor = 1.0
                if previous_cutoff:
                    prev_ratio = previous_cutoff.closing_rank / cutoff_rank if cutoff_rank > 0 else 1
                    if prev_ratio > 1.05:  # Cutoff increased significantly
                        trend_factor = 1.1
                    elif prev_ratio < 0.95:  # Cutoff decreased
                        trend_factor = 0.9

                # Calculate confidence based on rank ratio and trend
                if rank_ratio <= 0.7:
                    base_confidence = 0.95
                elif rank_ratio <= 0.85:
                    base_confidence = 0.85
                elif rank_ratio <= 1.0:
                    base_confidence = 0.7
                elif rank_ratio <= 1.15:
                    base_confidence = 0.4
                elif rank_ratio <= 1.3:
                    base_confidence = 0.2
                else:
                    base_confidence = 0.05

                # Apply trend adjustment
                confidence = min(1.0, base_confidence * trend_factor)

                # Adjust for college category (IITs are more competitive)
                if college.category == 'IIT':
                    confidence *= 0.9
                elif college.category in ['NIT', 'IIIT']:
                    confidence *= 1.05

                total_confidence += confidence
                college_count += 1
                best_confidence = max(best_confidence, confidence)

            if college_count > 0:
                avg_confidence = total_confidence / college_count
                branch_scores[branch] = {
                    'branch': branch,
                    'average_confidence': round(avg_confidence, 3),
                    'best_confidence': round(best_confidence, 3),
                    'college_count': college_count,
                    'predicted_chance': self.get_chance_description(avg_confidence)
                }

        # Sort branches by average confidence (descending)
        sorted_branches = sorted(branch_scores.values(), key=lambda x: -x['average_confidence'])

        # Convert to the expected format for frontend
        results = []
        for branch_data in sorted_branches[:20]:  # Top 20 branches
            results.append({
                'college_name': f"Best {branch_data['branch']} Colleges",
                'branch': branch_data['branch'],
                'category': 'Multiple',
                'location': 'Various',
                'nirf_ranking': None,
                'prediction_confidence': branch_data['average_confidence'],
                'predicted_chance': branch_data['predicted_chance'],
                'current_cutoff': 0,  # Not applicable for branch prediction
                'rank_difference': 0,  # Not applicable for branch prediction
                'exam_type': exam_type,
                'branch_score': branch_data
            })

        return results

    def get_chance_description(self, confidence):
        """Convert confidence score to chance description"""
        if confidence >= 0.8:
            return "Very High"
        elif confidence >= 0.6:
            return "High"
        elif confidence >= 0.4:
            return "Medium"
        elif confidence >= 0.2:
            return "Low"
        else:
            return "Very Low"

# Authentication Views
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        email = request.data.get('email')
        password = request.data.get('password')
        role = request.data.get('role')

        if not username or not email or not password:
            return Response({'error': 'Username, email, password, and role are required'}, status=status.HTTP_400_BAD_REQUEST)

        if role not in ['class_12', 'counselling']:
            return Response({'error': 'Invalid role. Must be "class_12" or "counselling"'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

        if User.objects.filter(email=email).exists():
            return Response({'error': 'Email already exists'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.create_user(username=username, email=email, password=password)
        UserProfile.objects.create(user=user, role=role)
        token = AuthToken.objects.create(user)

        return Response({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': role
            },
            'token': token[1]
        }, status=status.HTTP_201_CREATED)

class LoginView(KnoxLoginView):
    permission_classes = [AllowAny]

    def post(self, request, format=None):
        username = request.data.get('username')
        password = request.data.get('password')

        if not username or not password:
            return Response({'error': 'Username and password are required'}, status=status.HTTP_400_BAD_REQUEST)

        user = authenticate(username=username, password=password)
        if not user:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        # Set the authenticated user on the request before calling super()
        request.user = user
        login_response = super().post(request, format=None)
        return Response({
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'role': user.userprofile.role
            },
            'token': login_response.data['token']
        })

@api_view(['POST'])
def logout_view(request):
    """Logout endpoint to delete the token"""
    try:
        request.auth.delete()
        return Response({'message': 'Successfully logged out'}, status=status.HTTP_200_OK)
    except:
        return Response({'error': 'Invalid token'}, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT'])
@permission_classes([IsAuthenticated])
def user_profile(request):
    """Get/Update current user profile"""
    user = request.user
    try:
        profile = UserProfile.objects.get(user=user)
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=user)

    if request.method == 'GET':
        serializer = FullProfileSerializer(profile)
        return Response(serializer.data)
    elif request.method == 'PUT':
        serializer = FullProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            # Update user first/last name if provided
            user.first_name = serializer.validated_data.get('first_name', user.first_name)
            user.last_name = serializer.validated_data.get('last_name', user.last_name)
            user.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def train_model(request):
    """Endpoint to train the ML model"""
    try:
        cutoff_data = CutoffData.objects.all()
        if not cutoff_data.exists():
            return Response({'error': 'No cutoff data available for training'}, status=status.HTTP_400_BAD_REQUEST)

        predictor = CollegePredictor()
        mae, r2 = predictor.train_model(cutoff_data)

        # Save the model
        predictor.save_model('college_predictor_model.joblib')

        return Response({
            'message': 'Model trained successfully',
            'mean_absolute_error': mae,
            'r2_score': r2
        })
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
