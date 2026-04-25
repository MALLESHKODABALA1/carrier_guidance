from django.core.management.base import BaseCommand
from guidance.models import Company

class Command(BaseCommand):
    help = 'Populate Company model with real company data'

    def handle(self, *args, **options):
        # Clear existing companies
        Company.objects.all().delete()
        
        companies = [
            # IT/Technology Companies
            {
                'name': 'Infosys',
                'website': 'https://www.infosys.com',
                'description': 'Infosys is a global leader in next-generation digital services and consulting. The company enables clients in 46 countries to navigate their digital transformation.',
                'industry': 'IT',
                'headquarters': 'Bangalore, India',
                'founded_year': 1981,
                'employee_count': '250000+',
                'careers_offered': ['Software Engineer', 'Data Scientist', 'AI Engineer', 'Cloud Engineer', 'DevOps Engineer', 'Business Analyst'],
                'required_skills': ['programming', 'data_analysis', 'machine_learning', 'cloud_computing', 'problem_solving'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MCA', 'GRADUATE'],
                'salary_range': '3-25 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/infosys',
                'careers_page': 'https://www.infosys.com/careers'
            },
            {
                'name': 'TCS',
                'website': 'https://www.tcs.com',
                'description': 'Tata Consultancy Services is an IT services, consulting and business solutions organization that has partnered with many of the world\'s largest businesses.',
                'industry': 'IT',
                'headquarters': 'Mumbai, India',
                'founded_year': 1968,
                'employee_count': '600000+',
                'careers_offered': ['Software Developer', 'System Engineer', 'Data Analyst', 'AI Engineer', 'Business Analyst', 'Project Manager'],
                'required_skills': ['programming', 'data_analysis', 'system_design', 'communication', 'project_management'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MCA', 'GRADUATE'],
                'salary_range': '3-30 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/tata consultancy services',
                'careers_page': 'https://www.tcs.com/careers'
            },
            {
                'name': 'Wipro',
                'website': 'https://www.wipro.com',
                'description': 'Wipro Limited is a leading global information technology, consulting and business process services company.',
                'industry': 'IT',
                'headquarters': 'Bangalore, India',
                'founded_year': 1945,
                'employee_count': '200000+',
                'careers_offered': ['Software Engineer', 'Data Scientist', 'Cloud Architect', 'DevOps Engineer', 'QA Engineer'],
                'required_skills': ['programming', 'cloud_computing', 'testing', 'data_analysis', 'problem_solving'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MCA', 'GRADUATE'],
                'salary_range': '3-20 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/wipro',
                'careers_page': 'https://careers.wipro.com'
            },
            {
                'name': 'HCL Technologies',
                'website': 'https://www.hcltech.com',
                'description': 'HCL Technologies is a next-generation global technology company that helps enterprises reimagine their businesses for the digital age.',
                'industry': 'IT',
                'headquarters': 'Noida, India',
                'founded_year': 1976,
                'employee_count': '150000+',
                'careers_offered': ['Software Engineer', 'Data Analyst', 'Cloud Engineer', 'Network Engineer', 'Technical Support'],
                'required_skills': ['programming', 'networking', 'cloud_computing', 'technical_support', 'problem_solving'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MCA', 'GRADUATE'],
                'salary_range': '3-18 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/hcl-technologies',
                'careers_page': 'https://www.hcltech.com/careers'
            },
            
            # Startups and Tech Companies
            {
                'name': 'Flipkart',
                'website': 'https://www.flipkart.com',
                'description': 'Flipkart is India\'s largest e-commerce marketplace with over 100 million registered users.',
                'industry': 'E-commerce',
                'headquarters': 'Bangalore, India',
                'founded_year': 2007,
                'employee_count': '40000+',
                'careers_offered': ['Software Engineer', 'Data Scientist', 'Product Manager', 'Business Analyst', 'UX Designer'],
                'required_skills': ['programming', 'data_analysis', 'product_management', 'design', 'business_analysis'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MBA', 'GRADUATE'],
                'salary_range': '8-50 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/flipkart',
                'careers_page': 'https://www.flipkartcareers.com'
            },
            {
                'name': 'Swiggy',
                'website': 'https://www.swiggy.com',
                'description': 'Swiggy is India\'s largest online food ordering and delivery platform.',
                'industry': 'Food Tech',
                'headquarters': 'Bangalore, India',
                'founded_year': 2014,
                'employee_count': '5000+',
                'careers_offered': ['Software Engineer', 'Data Analyst', 'Product Manager', 'Operations Manager', 'Business Analyst'],
                'required_skills': ['programming', 'data_analysis', 'operations', 'business_analysis', 'problem_solving'],
                'education_requirements': ['BTECH', 'BE', 'BCA', 'MBA', 'GRADUATE'],
                'salary_range': '6-30 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/swiggy',
                'careers_page': 'https://careers.swiggy.com'
            },
            
            # Finance/Banking
            {
                'name': 'HDFC Bank',
                'website': 'https://www.hdfcbank.com',
                'description': 'HDFC Bank is one of India\'s premier banks providing a wide range of financial services.',
                'industry': 'Banking',
                'headquarters': 'Mumbai, India',
                'founded_year': 1994,
                'employee_count': '120000+',
                'careers_offered': ['Bank Manager', 'Financial Analyst', 'Relationship Manager', 'Credit Analyst', 'Operations Manager'],
                'required_skills': ['finance', 'accounting', 'customer_service', 'risk_analysis', 'communication'],
                'education_requirements': ['B.Com', 'BBA', 'MBA', 'GRADUATE'],
                'salary_range': '3-15 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/hdfc-bank',
                'careers_page': 'https://www.hdfcbank.com/careers'
            },
            {
                'name': 'ICICI Bank',
                'website': 'https://www.icicibank.com',
                'description': 'ICICI Bank is India\'s largest private sector bank with total assets of Rs. 14,761.31 Billion.',
                'industry': 'Banking',
                'headquarters': 'Mumbai, India',
                'founded_year': 1994,
                'employee_count': '100000+',
                'careers_offered': ['Bank Officer', 'Financial Analyst', 'Loan Officer', 'Operations Manager', 'Risk Analyst'],
                'required_skills': ['finance', 'accounting', 'customer_service', 'risk_management', 'communication'],
                'education_requirements': ['B.Com', 'BBA', 'MBA', 'GRADUATE'],
                'salary_range': '3-12 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/icici-bank',
                'careers_page': 'https://www.icicicareers.com'
            },
            
            # Healthcare
            {
                'name': 'Apollo Hospitals',
                'website': 'https://www.apollohospitals.com',
                'description': 'Apollo Hospitals is India\'s first corporate hospital and one of Asia\'s largest integrated healthcare organizations.',
                'industry': 'Healthcare',
                'headquarters': 'Chennai, India',
                'founded_year': 1983,
                'employee_count': '70000+',
                'careers_offered': ['Doctor', 'Nurse', 'Medical Officer', 'Healthcare Administrator', 'Lab Technician'],
                'required_skills': ['medical_knowledge', 'patient_care', 'communication', 'teamwork', 'attention_to_detail'],
                'education_requirements': ['MBBS', 'B.Sc Nursing', 'B.Pharma', 'GRADUATE'],
                'salary_range': '3-25 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/apollo-hospitals',
                'careers_page': 'https://careers.apollohospitals.com'
            },
            
            # Manufacturing
            {
                'name': 'Tata Motors',
                'website': 'https://www.tatamotors.com',
                'description': 'Tata Motors is India\'s largest automobile manufacturing company and a leader in commercial vehicles.',
                'industry': 'Automobile',
                'headquarters': 'Mumbai, India',
                'founded_year': 1945,
                'employee_count': '75000+',
                'careers_offered': ['Mechanical Engineer', 'Design Engineer', 'Production Manager', 'Quality Engineer', 'R&D Engineer'],
                'required_skills': ['engineering', 'design', 'manufacturing', 'quality_control', 'problem_solving'],
                'education_requirements': ['BTECH', 'BE', 'DIPLOMA', 'GRADUATE'],
                'salary_range': '4-20 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/tata-motors',
                'careers_page': 'https://careers.tatamotors.com'
            },
            
            # Consulting
            {
                'name': 'Deloitte',
                'website': 'https://www2.deloitte.com/in',
                'description': 'Deloitte provides industry-leading audit, consulting, tax, and advisory services to many of the world\'s most admired brands.',
                'industry': 'Consulting',
                'headquarters': 'New York, USA',
                'founded_year': 1845,
                'employee_count': '400000+',
                'careers_offered': ['Business Analyst', 'Management Consultant', 'Financial Advisor', 'Tax Consultant', 'IT Consultant'],
                'required_skills': ['business_analysis', 'consulting', 'finance', 'communication', 'problem_solving'],
                'education_requirements': ['B.Com', 'BBA', 'MBA', 'CA', 'GRADUATE'],
                'salary_range': '6-30 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/deloitte',
                'careers_page': 'https://www2.deloitte.com/in/en/careers.html'
            },
            
            # Media/Entertainment
            {
                'name': 'Red Chillies Entertainment',
                'website': 'https://www.redchillies.com',
                'description': 'Red Chillies Entertainment is a film production and distribution company established by Shah Rukh Khan and Gauri Khan.',
                'industry': 'Entertainment',
                'headquarters': 'Mumbai, India',
                'founded_year': 2002,
                'employee_count': '200+',
                'careers_offered': ['Animator', 'VFX Artist', 'Graphic Designer', 'Video Editor', 'Creative Director'],
                'required_skills': ['animation', 'design', 'creativity', 'video_editing', 'art'],
                'education_requirements': ['BFA', 'B.Des', 'Diploma', 'GRADUATE'],
                'salary_range': '4-25 LPA',
                'is_top_company': True,
                'linkedin_url': 'https://www.linkedin.com/company/red-chillies-entertainment',
                'careers_page': 'https://www.redchillies.com/careers'
            }
        ]
        
        # Create companies
        for company_data in companies:
            company = Company.objects.create(**company_data)
            self.stdout.write(
                self.style.SUCCESS(f'Created company: {company.name}')
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully created {len(companies)} companies')
        )
