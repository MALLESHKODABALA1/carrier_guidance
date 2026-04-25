import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_guidance.settings')
django.setup()

from guidance.models import Company, Career

# Check exact career names in companies
print('=== Exact Career Names Check ===')
for company in Company.objects.filter(industry='IT'):
    print(f'\n{company.name}:')
    for career in company.careers_offered:
        print(f'  "{career}"')
    
    # Check if 'ai_engineer' matches
    company_careers = set([career.lower() for career in company.careers_offered])
    print(f'  Lowercase careers: {company_careers}')
    print(f'  Has "ai_engineer": {"ai_engineer" in company_careers}')

print('\n=== AI Engineer Career Test ===')
career = Career.objects.filter(name='AI Engineer').first()
if career:
    print(f'Career name: "{career.name}"')
    print(f'Career name lowercase: "{career.name.lower()}"')
    
    # Test with Infosys
    infosys = Company.objects.filter(name='Infosys').first()
    if infosys:
        infosys_careers = set([career.lower() for career in infosys.careers_offered])
        print(f'Infosys careers: {infosys_careers}')
        print(f'Direct match: {career.name.lower() in infosys_careers}')
