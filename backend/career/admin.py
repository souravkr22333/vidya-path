from django.contrib import admin
from .models import AssessmentSession, AssessmentQuestion, AssessmentResponse


@admin.register(AssessmentSession)
class AssessmentSessionAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'recommended_stream', 'confidence_percentage', 'created_at', 'completed_at']
    list_filter = ['recommended_stream', 'created_at']
    search_fields = ['user__username', 'recommended_stream']
    readonly_fields = ['created_at', 'completed_at']


@admin.register(AssessmentQuestion)
class AssessmentQuestionAdmin(admin.ModelAdmin):
    list_display = ['id', 'section', 'question_number', 'question_text', 'is_active']
    list_filter = ['section', 'is_active']
    search_fields = ['question_text']
    list_editable = ['is_active']


@admin.register(AssessmentResponse)
class AssessmentResponseAdmin(admin.ModelAdmin):
    list_display = ['id', 'session', 'question', 'selected_option', 'selected_at']
    list_filter = ['selected_option', 'selected_at']
    search_fields = ['session__id']

