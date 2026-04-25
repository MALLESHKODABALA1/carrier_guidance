import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_guidance.settings')
django.setup()

from django.test import Client
from django.contrib.auth.models import User
from guidance.models import Resume

# Test form submission
print('=== Testing Resume Form Submission ===')

client = Client()

# Get user and login
user = User.objects.filter(username='mallesh').first()
if user:
    client.force_login(user)
    
    # Simulate form data
    form_data = {
        'full_name': 'Test User',
        'email': 'test@example.com',
        'phone': '1234567890',
        'address': 'Test Address',
        'objective': 'Test Objective',
        'linkedin': '',
        'github': '',
        'portfolio': '',
        'education_institution[]': ['Test University', 'Another University'],
        'education_degree[]': ['B.Tech', 'M.Tech'],
        'education_field[]': ['Computer Science', 'AI'],
        'education_start[]': ['2020', '2024'],
        'education_end[]': ['2024', '2026'],
        'education_grade[]': ['A+', 'A'],
        'exp_company[]': ['Test Company'],
        'exp_position[]': ['Software Engineer'],
        'exp_start[]': ['2024'],
        'exp_end[]': ['Present'],
        'exp_location[]': ['Bangalore'],
        'exp_description[]': ['Test description'],
        'project_name[]': ['Test Project'],
        'project_tech[]': ['Python, Django'],
        'project_description[]': ['Test project description'],
        'technical_skills': 'Python, JavaScript, Django',
        'soft_skills': 'Communication, Teamwork',
        'certifications': 'Test Certification\nAnother Certification',
        'languages': 'English\nHindi',
        'achievements': 'Test Achievement\nAnother Achievement',
        'hobbies': 'Reading, Coding'
    }
    
    # Submit form
    response = client.post('/resume/builder/', form_data)
    
    print(f'Response status: {response.status_code}')
    if response.status_code == 302:
        print(f'Redirect to: {response.url}')
    elif response.status_code == 200:
        print('Form submission returned 200 - checking for errors')
        # Check if there are any form errors in the response
        if hasattr(response, 'context') and response.context:
            print(f'Context keys: {response.context.keys()}')
    
    # Check if resume was updated
    resume = Resume.objects.filter(user=user).first()
    if resume:
        print(f'\\n=== Resume After Submission ===')
        print(f'Name: {resume.full_name}')
        print(f'Education entries: {len(resume.education)}')
        print(f'Experience entries: {len(resume.experience)}')
        print(f'Projects: {len(resume.projects)}')
        print(f'Skills: {resume.skills}')
        print(f'Education data: {resume.education}')
    else:
        print('No resume found after submission')
else:
    print('User mallesh not found')
