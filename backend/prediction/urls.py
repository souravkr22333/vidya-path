from django.urls import path
from . import views

urlpatterns = [
    # College prediction endpoints
    path('colleges/', views.CollegeListView.as_view(), name='college-list'),
    path('cutoffs/', views.CutoffDataView.as_view(), name='cutoff-data'),
    path('predict/', views.PredictCollegesView.as_view(), name='predict-colleges'),
    path('train-model/', views.train_model, name='train-model'),

    # Authentication endpoints
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.LoginView.as_view(), name='login'),
    path('auth/logout/', views.logout_view, name='logout'),
    path('auth/profile/', views.user_profile, name='user-profile'),
]
