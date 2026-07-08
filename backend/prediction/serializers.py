from rest_framework import serializers
from .models import College, CutoffData, PredictionModel, UserProfile

class CollegeSerializer(serializers.ModelSerializer):
    class Meta:
        model = College
        fields = '__all__'

class CutoffDataSerializer(serializers.ModelSerializer):
    college_name = serializers.CharField(source='college.name', read_only=True)
    college_category = serializers.CharField(source='college.category', read_only=True)
    branch = serializers.CharField(source='college.branch', read_only=True)

    class Meta:
        model = CutoffData
        fields = '__all__'

class PredictionInputSerializer(serializers.Serializer):
    jee_mains_rank = serializers.IntegerField(required=False, allow_null=True)
    jee_advanced_rank = serializers.IntegerField(required=False, allow_null=True)
    category = serializers.CharField(max_length=10, required=False, default='GEN')
    preferred_branches = serializers.ListField(
        child=serializers.CharField(max_length=15),
        required=False,
        allow_empty=True
    )
    preferred_college_types = serializers.ListField(
        child=serializers.CharField(max_length=10),
        required=False,
        allow_empty=True
    )

    def validate(self, data):
        # Ensure at least one rank is provided
        if not data.get('jee_mains_rank') and not data.get('jee_advanced_rank'):
            raise serializers.ValidationError("At least one rank (JEE Mains or JEE Advanced) must be provided.")
        return data

class PredictionResultSerializer(serializers.Serializer):
    college_name = serializers.CharField()
    branch = serializers.CharField()
    category = serializers.CharField()
    location = serializers.CharField()
    nirf_ranking = serializers.IntegerField()
    prediction_confidence = serializers.FloatField()
    predicted_chance = serializers.CharField()
    current_cutoff = serializers.IntegerField()
    rank_difference = serializers.IntegerField()
    exam_type = serializers.CharField()

class FullProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'phone', 'role', 'image', 'username', 'email']

class PredictionModelSerializer(serializers.ModelSerializer):
    class Meta:
        model = PredictionModel
        fields = '__all__'
