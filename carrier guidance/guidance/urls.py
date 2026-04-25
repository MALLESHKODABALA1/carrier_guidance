from django.urls import path
from . import views

app_name = 'guidance'

urlpatterns = [
    # Main pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    
    # User authentication
    path('register/', views.register, name='register'),
    
    # Core functionality
    path('input/', views.input_form, name='input_form'),
    path('process/', views.process_data, name='process_data'),
    path('results/', views.results, name='results'),
    
    # Career details and actions
    path('career/<int:career_id>/', views.career_detail, name='career_detail'),
    path('save/<int:career_id>/', views.save_result, name='save_result'),
    path('unsave/<int:career_id>/', views.unsave_result, name='unsave_result'),
    
    # Saved results
    path('saved/', views.saved_results, name='saved_results'),
    
    # Search
    path('search/', views.search_careers, name='search'),
    
    # User profile
    path('profile/', views.profile, name='profile'),
    
    # Advanced features
    path('scholarships/', views.scholarship_finder, name='scholarship_finder'),
    path('interview-prep/', views.interview_preparation, name='interview_prep'),
    path('career-path/<int:career_id>/', views.career_path_view, name='career_path'),
    path('skill-gap/<int:career_id>/', views.skill_gap_analysis, name='skill_gap'),
    path('alumni-stories/', views.alumni_success_stories, name='alumni_stories'),
    
    # Resume builder
    path('resume/builder/', views.resume_builder, name='resume_builder'),
    path('resume/preview/<int:resume_id>/', views.resume_preview, name='resume_preview'),
    path('resume/save/', views.save_resume, name='save_resume'),
    path('resume/my/', views.my_resumes, name='my_resumes'),
    
    # API endpoints
    path('api/suggestions/', views.api_career_suggestions, name='api_suggestions'),
]
