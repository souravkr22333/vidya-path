from django.contrib import admin
from .models import College, CutoffData, PredictionModel, UserProfile

@admin.register(College)
class CollegeAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'branch', 'quota']
    list_filter = ['category', 'branch']
    search_fields = ['name']

@admin.register(CutoffData)
class CutoffDataAdmin(admin.ModelAdmin):
    list_display = ['college', 'year', 'exam_type','closing_rank','category']
    list_filter = ['year', 'exam_type', 'college__category']
    search_fields = ['college__name']

@admin.register(PredictionModel)
class PredictionModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'accuracy', 'is_active', 'created_at']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role']
    list_filter = ['role']
    raw_id_fields = ['user']
