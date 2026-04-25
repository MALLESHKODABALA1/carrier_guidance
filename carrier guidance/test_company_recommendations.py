import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_guidance.settings')
django.setup()

from guidance.models import Company, Career

# Test company recommendations for different careers
print('=== Company Recommendations Test ===')

test_careers = ['AI Engineer', 'Software Engineer', 'Data Scientist', 'Animator', 'Financial Analyst']

for career_name in test_careers:
    career = Career.objects.filter(name=career_name).first()
    if career:
        print(f'\n--- {career_name} ---')
        
        # Simulate the matching logic from views.py
        career_name_lower = career.name.lower()
        career_name_underscore = career_name_lower.replace(' ', '_')
        
        matching_companies = []
        for company in Company.objects.all():
            company_careers = set([c.lower() for c in company.careers_offered])
            
            # Direct career match
            if career_name_lower in company_careers or career_name_underscore in company_careers:
                matching_companies.append(company.name)
                continue
            
            # Check skills match
            career_skills_set = set([skill.lower() for skill in career.skills])
            company_skills_set = set([skill.lower() for skill in company.required_skills])
            
            if len(career_skills_set.intersection(company_skills_set)) >= 2:
                matching_companies.append(f"{company.name} (skills match)")
        
        print(f'Matching companies: {matching_companies[:3]}')  # Show first 3
    else:
        print(f'\n--- {career_name} ---')
        print('Career not found')

print('\n=== Test Complete ===')
