from rest_framework import serializers
from .models import AssessmentSession, AssessmentQuestion, AssessmentResponse


class AssessmentQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentQuestion
        fields = [
            'id', 'section', 'question_number', 'question_text',
            'option_a', 'option_b', 'option_c', 'option_d'
        ]


class AssessmentResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = AssessmentResponse
        fields = ['id', 'question', 'selected_option']


class AssessmentSessionSerializer(serializers.ModelSerializer):
    responses = AssessmentResponseSerializer(many=True, read_only=True)
    
    class Meta:
        model = AssessmentSession
        fields = [
            'id', 'created_at', 'completed_at',
            'pcm_score', 'pcb_score', 'commerce_score', 'arts_score',
            'aptitude_score', 'interest_score', 'personality_score',
            'recommended_stream', 'confidence_percentage', 'responses'
        ]


class AssessmentSubmitSerializer(serializers.Serializer):
    """Serializer for submitting assessment responses"""
    responses = serializers.ListField(
        child=serializers.DictField(
            child=serializers.CharField()
        )
    )


class AssessmentResultSerializer(serializers.Serializer):
    """Serializer for assessment results"""
    recommended_stream = serializers.CharField()
    confidence_percentage = serializers.FloatField()
    stream_scores = serializers.DictField()
    section_breakdown = serializers.DictField()
    strengths = serializers.ListField()
    suggestions = serializers.ListField()

