import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_guidance.settings')
django.setup()

from guidance.models import Resume
from django.contrib.auth.models import User

# Test creating a resume with sample data
print('=== Testing Resume Creation ===')

user = User.objects.first()
if user:
    print(f'Testing with user: {user.username}')
    
    # Create test resume data
    test_education = [
        {
            'institution': 'Test University',
            'degree': 'B.Tech',
            'field': 'Computer Science',
            'start': '2020',
            'end': '2024',
            'grade': 'A+'
        }
    ]
    
    test_experience = [
        {
            'company': 'Test Company',
            'position': 'Software Engineer',
            'start': '2024',
            'end': 'Present',
            'location': 'Bangalore',
            'description': 'Working on web applications'
        }
    ]
    
    test_skills = {
        'Technical': ['Python', 'JavaScript', 'Django'],
        'Soft Skills': ['Communication', 'Teamwork']
    }
    
    test_projects = [
        {
            'name': 'Test Project',
            'technologies': 'Python, Django',
            'description': 'A web application for testing'
        }
    ]
    
    # Update existing resume
    resume = Resume.objects.filter(user=user).first()
    if resume:
        resume.education = test_education
        resume.experience = test_experience
        resume.skills = test_skills
        resume.projects = test_projects
        resume.certifications = ['Test Certification']
        resume.languages = ['English', 'Hindi']
        resume.achievements = ['Test Achievement']
        resume.hobbies = ['Reading', 'Coding']
        resume.save()
        
        print('Resume updated successfully!')
        print(f'Education entries: {len(resume.education)}')
        print(f'Experience entries: {len(resume.experience)}')
        print(f'Projects: {len(resume.projects)}')
        print(f'Skills: {resume.skills}')
    else:
        print('No resume found for user')
else:
    print('No user found')
