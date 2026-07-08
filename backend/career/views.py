from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.utils import timezone
from django.db import transaction

from .models import AssessmentSession, AssessmentQuestion, AssessmentResponse
from .serializers import (
    AssessmentQuestionSerializer,
    AssessmentSessionSerializer,
    AssessmentSubmitSerializer,
    AssessmentResultSerializer
)


class GetAssessmentQuestions(APIView):
    """Get all assessment questions grouped by section"""
    permission_classes = [AllowAny]
    
    def get(self, request):
        section = request.GET.get('section')  # Optional filter
        
        if section:
            questions = AssessmentQuestion.objects.filter(
                section=section.upper(),
                is_active=True
            ).order_by('question_number')
        else:
            questions = AssessmentQuestion.objects.filter(
                is_active=True
            ).order_by('section', 'question_number')
        
        # Group by section
        grouped = {
            'APTITUDE': [],
            'INTEREST': [],
            'PERSONALITY': []
        }
        
        for q in questions:
            serializer = AssessmentQuestionSerializer(q)
            grouped[q.section].append(serializer.data)
        
        return Response({
            'questions': grouped,
            'sections': [
                {'id': 'APTITUDE', 'name': 'Aptitude', 'question_count': len(grouped['APTITUDE'])},
                {'id': 'INTEREST', 'name': 'Interests', 'question_count': len(grouped['INTEREST'])},
                {'id': 'PERSONALITY', 'name': 'Personality Traits', 'question_count': len(grouped['PERSONALITY'])}
            ]
        })


class SubmitAssessment(APIView):
    """Submit assessment responses and get recommendations"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        serializer = AssessmentSubmitSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        responses_data = serializer.validated_data['responses']
        
        # Validate minimum responses
        if len(responses_data) < 30:
            return Response(
                {'error': 'Please answer all questions before submitting'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get authenticated user if available
        user = None
        if request.user.is_authenticated:
            user = request.user
        
        try:
            with transaction.atomic():
                # Create new assessment session with user if authenticated
                session = AssessmentSession.objects.create(user=user)
                
                # Process responses
                stream_scores = {
                    'PCM': 0,
                    'PCB': 0,
                    'COMMERCE': 0,
                    'ARTS': 0
                }
                
                section_scores = {
                    'APTITUDE': [],
                    'INTEREST': [],
                    'PERSONALITY': []
                }
                
                for response_data in responses_data:
                    question_id = response_data.get('question_id')
                    selected_option = response_data.get('option', '').upper()
                    
                    if not question_id or not selected_option:
                        continue
                    
                    try:
                        question = AssessmentQuestion.objects.get(id=question_id)
                    except AssessmentQuestion.DoesNotExist:
                        continue
                    
                    # Get score mapping for selected option
                    option_key = f'option_{selected_option.lower()}_streams'
                    score_mapping = getattr(question, option_key, {})
                    
                    # Add scores to streams
                    for stream, score in score_mapping.items():
                        if stream in stream_scores:
                            stream_scores[stream] += score
                    
                    # Track section scores
                    if question.section in section_scores:
                        section_scores[question.section].append(score_mapping)
                    
                    # Save response
                    AssessmentResponse.objects.create(
                        session=session,
                        question=question,
                        selected_option=selected_option
                    )
                
                # Calculate final section scores (average)
                for section, scores in section_scores.items():
                    if scores:
                        total = sum(
                            sum(s.values()) for s in scores
                        )
                        section_scores[section] = total / len(scores)
                    else:
                        section_scores[section] = 0
                
                # Find recommended stream
                max_score = max(stream_scores.values())
                total_score = sum(stream_scores.values())
                
                if total_score > 0:
                    confidence = (max_score / total_score) * 100
                else:
                    confidence = 0
                
                # Determine recommended stream
                recommended = max(stream_scores, key=stream_scores.get)
                
                # Update session with results
                session.pcm_score = stream_scores['PCM']
                session.pcb_score = stream_scores['PCB']
                session.commerce_score = stream_scores['COMMERCE']
                session.arts_score = stream_scores['ARTS']
                session.aptitude_score = section_scores['APTITUDE']
                session.interest_score = section_scores['INTEREST']
                session.personality_score = section_scores['PERSONALITY']
                session.recommended_stream = recommended
                session.confidence_percentage = confidence
                session.completed_at = timezone.now()
                session.save()
                
                # Generate strengths and suggestions
                strengths = self._generate_strengths(stream_scores, section_scores)
                suggestions = self._generate_suggestions(recommended, stream_scores)
                
                result = {
                    'session_id': session.id,
                    'recommended_stream': recommended,
                    'confidence_percentage': round(confidence, 2),
                    'stream_scores': {k: round(v, 2) for k, v in stream_scores.items()},
                    'section_breakdown': {
                        'aptitude': round(section_scores['APTITUDE'], 2),
                        'interest': round(section_scores['INTEREST'], 2),
                        'personality': round(section_scores['PERSONALITY'], 2)
                    },
                    'strengths': strengths,
                    'suggestions': suggestions
                }
                
                return Response(result, status=status.HTTP_200_OK)
                
        except Exception as e:
            return Response(
                {'error': f'Error processing assessment: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    def _generate_strengths(self, stream_scores, section_scores):
        """Generate personalized strengths based on scores"""
        strengths = []
        
        # Determine dominant aptitude
        if section_scores['APTITUDE'] > 20:
            strengths.append("Strong analytical and problem-solving abilities")
        if section_scores['APTITUDE'] > 15:
            strengths.append("Good numerical and logical reasoning skills")
            
        # Determine dominant interest
        if section_scores['INTEREST'] > 20:
            strengths.append("Keen interest in exploring new ideas and concepts")
        if section_scores['PERSONALITY'] > 15:
            strengths.append("Good interpersonal and communication skills")
        
        # Add stream-specific strengths
        max_stream = max(stream_scores, key=stream_scores.get)
        if max_stream == 'PCM':
            strengths.append("Strong aptitude for mathematics and physics")
        elif max_stream == 'PCB':
            strengths.append("Interest in biological sciences and healthcare")
        elif max_stream == 'COMMERCE':
            strengths.append("Good understanding of business and finance")
        elif max_stream == 'ARTS':
            strengths.append("Creative thinking and artistic appreciation")
        
        return strengths[:4]  # Return top 4 strengths
    
    def _generate_suggestions(self, recommended_stream, stream_scores):
        """Generate suggestions based on recommended stream"""
        suggestions = []
        
        stream_full_names = {
            'PCM': 'Science (PCM)',
            'PCB': 'Science (PCB)',
            'COMMERCE': 'Commerce',
            'ARTS': 'Arts'
        }
        
        suggestions.append(
            f"Based on your assessment, {stream_full_names.get(recommended_stream, recommended_stream)} "
            f"is your recommended stream with {round((stream_scores[recommended_stream] / sum(stream_scores.values())) * 100)}% match."
        )
        
        if recommended_stream == 'PCM':
            suggestions.append("Consider careers in Engineering, Architecture, Data Science, or Aviation")
            suggestions.append("Focus on strengthening Mathematics and Physics concepts")
        elif recommended_stream == 'PCB':
            suggestions.append("Consider careers in Medicine, Biotechnology, Pharmacy, or Agriculture")
            suggestions.append("Focus on building strong foundations in Biology and Chemistry")
        elif recommended_stream == 'COMMERCE':
            suggestions.append("Consider careers in Chartered Accountancy, Business, Finance, or Law")
            suggestions.append("Develop skills in accounting and business management")
        elif recommended_stream == 'ARTS':
            suggestions.append("Consider careers in Design, Media, Journalism, or Psychology")
            suggestions.append("Explore creative fields and humanities subjects")
        
        return suggestions


class GetAssessmentResult(APIView):
    """Get a specific assessment result by ID"""
    permission_classes = [AllowAny]
    
    def get(self, request, session_id):
        try:
            session = AssessmentSession.objects.get(id=session_id)
            
            result = {
                'session_id': session.id,
                'recommended_stream': session.recommended_stream,
                'confidence_percentage': round(session.confidence_percentage, 2),
                'stream_scores': {
                    'PCM': round(session.pcm_score, 2),
                    'PCB': round(session.pcb_score, 2),
                    'COMMERCE': round(session.commerce_score, 2),
                    'ARTS': round(session.arts_score, 2)
                },
                'section_breakdown': {
                    'aptitude': round(session.aptitude_score, 2),
                    'interest': round(session.interest_score, 2),
                    'personality': round(session.personality_score, 2)
                },
                'completed_at': session.completed_at
            }
            
            return Response(result, status=status.HTTP_200_OK)
            
        except AssessmentSession.DoesNotExist:
            return Response(
                {'error': 'Assessment session not found'},
                status=status.HTTP_404_NOT_FOUND
            )


class GetLatestAssessmentResult(APIView):
    """Get the latest assessment result by session_id"""
    permission_classes = [AllowAny]
    
    def get(self, request, session_id):
        try:
            session = AssessmentSession.objects.get(id=session_id)
            
            stream_scores = {
                'PCM': session.pcm_score,
                'PCB': session.pcb_score,
                'COMMERCE': session.commerce_score,
                'ARTS': session.arts_score
            }
            
            section_scores = {
                'APTITUDE': session.aptitude_score,
                'INTEREST': session.interest_score,
                'PERSONALITY': session.personality_score
            }
            
            strengths = self._generate_strengths(stream_scores, section_scores)
            suggestions = self._generate_suggestions(session.recommended_stream, stream_scores)
            
            result = {
                'session_id': session.id,
                'recommended_stream': session.recommended_stream,
                'confidence_percentage': round(session.confidence_percentage, 2),
                'stream_scores': {
                    'PCM': round(session.pcm_score, 2),
                    'PCB': round(session.pcb_score, 2),
                    'COMMERCE': round(session.commerce_score, 2),
                    'ARTS': round(session.arts_score, 2)
                },
                'section_breakdown': {
                    'aptitude': round(session.aptitude_score, 2),
                    'interest': round(session.interest_score, 2),
                    'personality': round(session.personality_score, 2)
                },
                'strengths': strengths,
                'suggestions': suggestions,
                'completed_at': session.completed_at
            }
            
            return Response(result, status=status.HTTP_200_OK)
            
        except AssessmentSession.DoesNotExist:
            return Response(
                {'error': 'Assessment session not found'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    def _generate_strengths(self, stream_scores, section_scores):
        strengths = []
        if section_scores['APTITUDE'] > 20:
            strengths.append("Strong analytical and problem-solving abilities")
        if section_scores['APTITUDE'] > 15:
            strengths.append("Good numerical and logical reasoning skills")
        if section_scores['INTEREST'] > 20:
            strengths.append("Keen interest in exploring new ideas and concepts")
        if section_scores['PERSONALITY'] > 15:
            strengths.append("Good interpersonal and communication skills")
        
        max_stream = max(stream_scores, key=stream_scores.get)
        if max_stream == 'PCM':
            strengths.append("Strong aptitude for mathematics and physics")
        elif max_stream == 'PCB':
            strengths.append("Interest in biological sciences and healthcare")
        elif max_stream == 'COMMERCE':
            strengths.append("Good understanding of business and finance")
        elif max_stream == 'ARTS':
            strengths.append("Creative thinking and artistic appreciation")
        
        return strengths[:4]
    
    def _generate_suggestions(self, recommended_stream, stream_scores):
        suggestions = []
        stream_full_names = {
            'PCM': 'Science (PCM)',
            'PCB': 'Science (PCB)',
            'COMMERCE': 'Commerce',
            'ARTS': 'Arts'
        }
        
        total = sum(stream_scores.values())
        if total > 0:
            match_pct = (stream_scores[recommended_stream] / total) * 100
            suggestions.append(
                f"Based on your assessment, {stream_full_names.get(recommended_stream, recommended_stream)} "
                f"is your recommended stream with {round(match_pct)}% match."
            )
        
        if recommended_stream == 'PCM':
            suggestions.append("Consider careers in Engineering, Architecture, Data Science, or Aviation")
        elif recommended_stream == 'PCB':
            suggestions.append("Consider careers in Medicine, Biotechnology, Pharmacy, or Agriculture")
        elif recommended_stream == 'COMMERCE':
            suggestions.append("Consider careers in Chartered Accountancy, Business, Finance, or Law")
        elif recommended_stream == 'ARTS':
            suggestions.append("Consider careers in Design, Media, Journalism, or Psychology")
        
        return suggestions


class GetUserAssessmentResult(APIView):
    """Get the latest assessment result for the authenticated user"""
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        # Get the latest completed assessment for this user
        session = AssessmentSession.objects.filter(
            user=request.user,
            completed_at__isnull=False
        ).order_by('-completed_at').first()
        
        if not session:
            return Response(
                {'error': 'No assessment found. Please take an assessment first.'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        stream_scores = {
            'PCM': session.pcm_score,
            'PCB': session.pcb_score,
            'COMMERCE': session.commerce_score,
            'ARTS': session.arts_score
        }
        
        section_scores = {
            'APTITUDE': session.aptitude_score,
            'INTEREST': session.interest_score,
            'PERSONALITY': session.personality_score
        }
        
        strengths = self._generate_strengths(stream_scores, section_scores)
        suggestions = self._generate_suggestions(session.recommended_stream, stream_scores)
        
        result = {
            'session_id': session.id,
            'recommended_stream': session.recommended_stream,
            'confidence_percentage': round(session.confidence_percentage, 2),
            'stream_scores': {
                'PCM': round(session.pcm_score, 2),
                'PCB': round(session.pcb_score, 2),
                'COMMERCE': round(session.commerce_score, 2),
                'ARTS': round(session.arts_score, 2)
            },
            'section_breakdown': {
                'aptitude': round(session.aptitude_score, 2),
                'interest': round(session.interest_score, 2),
                'personality': round(session.personality_score, 2)
            },
            'strengths': strengths,
            'suggestions': suggestions,
            'completed_at': session.completed_at
        }
        
        return Response(result, status=status.HTTP_200_OK)
    
    def _generate_strengths(self, stream_scores, section_scores):
        strengths = []
        if section_scores['APTITUDE'] > 20:
            strengths.append("Strong analytical and problem-solving abilities")
        if section_scores['APTITUDE'] > 15:
            strengths.append("Good numerical and logical reasoning skills")
        if section_scores['INTEREST'] > 20:
            strengths.append("Keen interest in exploring new ideas and concepts")
        if section_scores['PERSONALITY'] > 15:
            strengths.append("Good interpersonal and communication skills")
        
        max_stream = max(stream_scores, key=stream_scores.get)
        if max_stream == 'PCM':
            strengths.append("Strong aptitude for mathematics and physics")
        elif max_stream == 'PCB':
            strengths.append("Interest in biological sciences and healthcare")
        elif max_stream == 'COMMERCE':
            strengths.append("Good understanding of business and finance")
        elif max_stream == 'ARTS':
            strengths.append("Creative thinking and artistic appreciation")
        
        return strengths[:4]
    
    def _generate_suggestions(self, recommended_stream, stream_scores):
        suggestions = []
        stream_full_names = {
            'PCM': 'Science (PCM)',
            'PCB': 'Science (PCB)',
            'COMMERCE': 'Commerce',
            'ARTS': 'Arts'
        }
        
        total = sum(stream_scores.values())
        if total > 0:
            match_pct = (stream_scores[recommended_stream] / total) * 100
            suggestions.append(
                f"Based on your assessment, {stream_full_names.get(recommended_stream, recommended_stream)} "
                f"is your recommended stream with {round(match_pct)}% match."
            )
        
        if recommended_stream == 'PCM':
            suggestions.append("Consider careers in Engineering, Architecture, Data Science, or Aviation")
        elif recommended_stream == 'PCB':
            suggestions.append("Consider careers in Medicine, Biotechnology, Pharmacy, or Agriculture")
        elif recommended_stream == 'COMMERCE':
            suggestions.append("Consider careers in Chartered Accountancy, Business, Finance, or Law")
        elif recommended_stream == 'ARTS':
            suggestions.append("Consider careers in Design, Media, Journalism, or Psychology")
        
        return suggestions


class SeedQuestions(APIView):
    """Seed assessment questions (admin endpoint)"""
    permission_classes = [AllowAny]
    
    def post(self, request):
        # Check for admin secret (simple protection)
        secret = request.data.get('secret', '')
        if secret != 'admin_secret_123':
            return Response(
                {'error': 'Unauthorized'},
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        questions = self._get_questions()
        created_count = 0
        
        for q_data in questions:
            question, created = AssessmentQuestion.objects.update_or_create(
                section=q_data['section'],
                question_number=q_data['question_number'],
                defaults=q_data
            )
            if created:
                created_count += 1
        
        return Response({
            'message': f'Successfully seeded {len(questions)} questions',
            'created': created_count
        })
    
    def _get_questions(self):
        """Return all assessment questions"""
        questions = []
        
        # APTITUDE QUESTIONS (10 questions)
        aptitude_questions = [
            {
                'section': 'APTITUDE',
                'question_number': 1,
                'question_text': 'Solve this: 15 x 4 + 20 ÷ 5 - 10 = ?',
                'option_a': '50', 'option_b': '60', 'option_c': '70', 'option_d': '40',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            },
            {
                'section': 'APTITUDE',
                'question_number': 2,
                'question_text': 'Which number comes next in the series: 2, 6, 12, 20, 30, ?',
                'option_a': '40', 'option_b': '42', 'option_c': '44', 'option_d': '46',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            },
            {
                'section': 'APTITUDE',
                'question_number': 3,
                'question_text': 'If CLOUD is coded as DMPVE, how is RAIN coded?',
                'option_a': 'SBJO', 'option_b': 'SBJO', 'option_c': 'SBON', 'option_d': 'SBJN',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            },
            {
                'section': 'APTITUDE',
                'question_number': 4,
                'question_text': 'Find the odd one out: Apple, Mango, Carrot, Orange',
                'option_a': 'Apple', 'option_b': 'Mango', 'option_c': 'Carrot', 'option_d': 'Orange',
                'option_a_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_c_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_d_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
            },
            {
                'section': 'APTITUDE',
                'question_number': 5,
                'question_text': 'A train travels 240 km in 4 hours. What is its speed?',
                'option_a': '50 km/h', 'option_b': '60 km/h', 'option_c': '70 km/h', 'option_d': '80 km/h',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            },
            {
                'section': 'APTITUDE',
                'question_number': 6,
                'question_text': 'What comes next: AZ, BY, CX, ?',
                'option_a': 'DW', 'option_b': 'DV', 'option_c': 'DW', 'option_d': 'DX',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
            },
            {
                'section': 'APTITUDE',
                'question_number': 7,
                'question_text': 'Complete the pattern: 1, 1, 2, 3, 5, 8, ?',
                'option_a': '11', 'option_b': '13', 'option_c': '12', 'option_d': '14',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            },
            {
                'section': 'APTITUDE',
                'question_number': 8,
                'question_text': 'Which shape comes next in: □, △, ○, □, △, ?',
                'option_a': '○', 'option_b': '□', 'option_c': '△', 'option_d': '☆',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 3},
            },
            {
                'section': 'APTITUDE',
                'question_number': 9,
                'question_text': 'If 5 workers can build 5 houses in 5 days, how many days do 10 workers need to build 10 houses?',
                'option_a': '5 days', 'option_b': '10 days', 'option_c': '7 days', 'option_d': '3 days',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_b_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_c_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
                'option_d_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 1},
            },
            {
                'section': 'APTITUDE',
                'question_number': 10,
                'question_text': 'Choose the word that cannot be formed from "EDUCATION":',
                'option_a': 'ACTION', 'option_b': 'CAUTION', 'option_c': 'DANCE', 'option_d': 'NOTICE',
                'option_a_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
                'option_b_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
                'option_c_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
                'option_d_streams': {'PCM': 2, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 3},
            },
        ]
        questions.extend(aptitude_questions)
        
        # INTEREST QUESTIONS (10 questions)
        interest_questions = [
            {
                'section': 'INTEREST',
                'question_number': 1,
                'question_text': 'Which activity do you enjoy the most?',
                'option_a': 'Solving math problems and puzzles', 'option_b': 'Conducting science experiments', 'option_c': 'Managing a small business project', 'option_d': 'Creating art or writing stories',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 2,
                'question_text': 'What type of books do you prefer reading?',
                'option_a': 'Science and Technology', 'option_b': 'Biography and History', 'option_c': 'Business and Economics', 'option_d': 'Literature and Poetry',
                'option_a_streams': {'PCM': 3, 'PCB': 3, 'COMMERCE': 1, 'ARTS': 1},
                'option_b_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 3,
                'question_text': 'Which subject interests you the most?',
                'option_a': 'Mathematics', 'option_b': 'Biology', 'option_c': 'Accountancy', 'option_d': 'Psychology',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'PCM': 1, 'PCB': 1, 'ARTS': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 1, 'PCM': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 4,
                'question_text': 'What do you like to do in your free time?',
                'option_a': 'Building or fixing things', 'option_b': 'Observing nature and animals', 'option_c': 'Planning events or budgets', 'option_d': 'Drawing, painting, or playing music',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 5,
                'question_text': 'Which career would you prefer?',
                'option_a': 'Software Engineer', 'option_b': 'Doctor', 'option_c': 'Chartered Accountant', 'option_d': 'Journalist',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'PCM': 1, 'PCB': 1, 'ARTS': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 6,
                'question_text': 'What type of movies do you enjoy?',
                'option_a': 'Sci-Fi and Action', 'option_b': 'Documentaries', 'option_c': 'Business dramas', 'option_d': 'Independent films',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 7,
                'question_text': 'Which skill would you like to develop?',
                'option_a': 'Programming and coding', 'option_b': 'Medical knowledge', 'option_c': 'Financial planning', 'option_d': 'Creative writing',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 8,
                'question_text': 'What topics do you discuss with friends?',
                'option_a': 'Technology and gadgets', 'option_b': 'Health and environment', 'option_c': 'Money and investments', 'option_d': 'Art and culture',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 9,
                'question_text': 'Which activity seems most appealing?',
                'option_a': 'Designing a website', 'option_b': 'Researching diseases', 'option_c': 'Starting a company', 'option_d': 'Making a film',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'INTEREST',
                'question_number': 10,
                'question_text': 'What would you like to learn more about?',
                'option_a': 'How computers work', 'option_b': 'How the human body works', 'option_c': 'How markets work', 'option_d': 'How people think',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 1, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 1, 'ARTS': 1},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 2, 'PCM': 1, 'PCB': 1},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 1, 'PCM': 1},
            },
        ]
        questions.extend(interest_questions)
        
        # PERSONALITY QUESTIONS (10 questions)
        personality_questions = [
            {
                'section': 'PERSONALITY',
                'question_number': 1,
                'question_text': 'In a group project, what role do you prefer?',
                'option_a': 'Leading and organizing', 'option_b': 'Researching and planning', 'option_c': 'Supporting and coordinating', 'option_d': 'Creative brainstorming',
                'option_a_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 3, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 2, 'PCB': 2},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 2,
                'question_text': 'How do you prefer to work?',
                'option_a': 'Independently', 'option_b': 'In a team', 'option_c': 'With guidance', 'option_d': 'Mix of both',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_b_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_c_streams': {'PCB': 3, 'COMMERCE': 2, 'ARTS': 2, 'PCM': 2},
                'option_d_streams': {'COMMERCE': 2, 'ARTS': 2, 'PCM': 2, 'PCB': 2},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 3,
                'question_text': 'When faced with a problem, you usually:',
                'option_a': 'Analyze logically and find a solution', 'option_b': 'Research thoroughly before acting', 'option_c': 'Discuss with others', 'option_d': 'Trust your intuition',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 4,
                'question_text': 'What motivates you the most?',
                'option_a': 'Achievement and success', 'option_b': 'Making a difference', 'option_c': 'Financial security', 'option_d': 'Creative expression',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 3, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'ARTS': 2, 'COMMERCE': 2, 'PCM': 2},
                'option_c_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 5,
                'question_text': 'How do you handle stress?',
                'option_a': 'Work harder to solve it', 'option_b': 'Take a step back and analyze', 'option_c': 'Talk to friends/family', 'option_d': 'Express through creative outlets',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'PCB': 2, 'COMMERCE': 2, 'PCM': 1},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 6,
                'question_text': 'When learning something new, you prefer:',
                'option_a': 'Hands-on practice', 'option_b': 'Reading and research', 'option_c': 'Learning from others', 'option_d': 'Experimenting freely',
                'option_a_streams': {'PCM': 3, 'PCB': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 2, 'PCB': 2},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 7,
                'question_text': 'What describes you best?',
                'option_a': 'Practical and logical', 'option_b': 'Curious and analytical', 'option_c': 'Social and outgoing', 'option_d': 'Imaginative and creative',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 3, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 8,
                'question_text': 'When making decisions, you rely on:',
                'option_a': 'Facts and data', 'option_b': 'Research and evidence', 'option_c': 'Discussion and consensus', 'option_d': 'Gut feeling',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCB': 2, 'PCM': 2},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 9,
                'question_text': 'How do you prefer to communicate?',
                'option_a': 'Direct and factual', 'option_b': 'Through writing', 'option_c': 'Through discussion', 'option_d': 'Through creative expression',
                'option_a_streams': {'PCM': 3, 'COMMERCE': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 3},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
            {
                'section': 'PERSONALITY',
                'question_number': 10,
                'question_text': 'What type of environment do you thrive in?',
                'option_a': 'Structured and organized', 'option_b': 'Research-oriented', 'option_c': 'Dynamic and social', 'option_d': 'Flexible and creative',
                'option_a_streams': {'COMMERCE': 3, 'PCM': 2, 'PCB': 2, 'ARTS': 1},
                'option_b_streams': {'PCB': 3, 'PCM': 2, 'COMMERCE': 2, 'ARTS': 2},
                'option_c_streams': {'COMMERCE': 3, 'ARTS': 3, 'PCB': 2, 'PCM': 2},
                'option_d_streams': {'ARTS': 3, 'COMMERCE': 2, 'PCM': 1, 'PCB': 1},
            },
        ]
        questions.extend(personality_questions)
        
        return questions

