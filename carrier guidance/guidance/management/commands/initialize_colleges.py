from django.core.management.base import BaseCommand
from guidance.models import College, Career


class Command(BaseCommand):
    help = 'Initialize colleges and job details for career guidance'

    def handle(self, *args, **options):
        # Create top colleges for different education levels
        colleges_data = [
            # BCA Colleges - Karnataka Focus
            {'name': 'Christ University, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 1, 
             'description': 'Premier institution for computer applications', 'courses_offered': ['BCA', 'MCA'], 
             'admission_requirements': '12th pass with 50% marks', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '85%'},
            {'name': 'Symbiosis Centre for Computer Studies, Pune', 'location': 'Pune, Maharashtra', 'education_level': 'BCA', 'ranking': 2,
             'description': 'Excellent computer applications program', 'courses_offered': ['BCA', 'BBA(IT)'], 
             'admission_requirements': '12th pass with entrance test', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '90%'},
            {'name': 'Loyola College, Chennai', 'location': 'Chennai, Tamil Nadu', 'education_level': 'BCA', 'ranking': 3,
             'description': 'Top arts and science college', 'courses_offered': ['BCA', 'B.Sc Computer Science'], 
             'admission_requirements': '12th pass with merit', 'fee_range': '₹50K-1 Lakh/year', 'placement_rate': '80%'},
            {'name': 'St. Joseph\'s College of Commerce, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 4,
             'description': 'Top commerce and computer applications college', 'courses_offered': ['BCA', 'B.Com'], 
             'admission_requirements': '12th pass with good marks', 'fee_range': '₹80K-1.5 Lakhs/year', 'placement_rate': '82%'},
            {'name': 'Mount Carmel College, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 5,
             'description': 'Premier women\'s college with strong BCA program', 'courses_offered': ['BCA', 'B.Sc CS'], 
             'admission_requirements': '12th pass with entrance', 'fee_range': '₹70K-1.2 Lakhs/year', 'placement_rate': '78%'},
            {'name': 'Jain College, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 6,
             'description': 'Leading private college in Bangalore', 'courses_offered': ['BCA', 'BBA', 'B.Com'], 
             'admission_requirements': '12th pass with merit', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '75%'},
            {'name': 'Maharaja\'s College, Mysore', 'location': 'Mysore, Karnataka', 'education_level': 'BCA', 'ranking': 7,
             'description': 'Historic institution with modern programs', 'courses_offered': ['BCA', 'B.Sc Computer Science'], 
             'admission_requirements': '12th pass with good marks', 'fee_range': '₹30K-80K/year', 'placement_rate': '70%'},
            {'name': 'St. Mary\'s College, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 8,
             'description': 'Reputed college for computer applications', 'courses_offered': ['BCA', 'B.Sc IT'], 
             'admission_requirements': '12th pass with entrance', 'fee_range': '₹60K-1 Lakh/year', 'placement_rate': '72%'},
            {'name': 'Vijaya College, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 9,
             'description': 'Good BCA program with affordable fees', 'courses_offered': ['BCA', 'B.Com'], 
             'admission_requirements': '12th pass with merit', 'fee_range': '₹40K-80K/year', 'placement_rate': '68%'},
            {'name': 'National College, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BCA', 'ranking': 10,
             'description': 'Established college with strong computer science department', 'courses_offered': ['BCA', 'B.Sc CS'], 
             'admission_requirements': '12th pass with good marks', 'fee_range': '₹50K-90K/year', 'placement_rate': '65%'},
            
            # B.Tech Colleges - Karnataka Focus
            {'name': 'IIT Bombay', 'location': 'Mumbai, Maharashtra', 'education_level': 'BTECH', 'ranking': 1,
             'description': 'Premier engineering institute', 'courses_offered': ['B.Tech CS', 'B.Tech IT', 'B.Tech ECE'], 
             'admission_requirements': 'JEE Advanced', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '95%'},
            {'name': 'IIT Delhi', 'location': 'New Delhi', 'education_level': 'BTECH', 'ranking': 2,
             'description': 'Top engineering college', 'courses_offered': ['B.Tech CS', 'B.Tech Mechanical', 'B.Tech EE'], 
             'admission_requirements': 'JEE Advanced', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '94%'},
            {'name': 'IIT Madras', 'location': 'Chennai, Tamil Nadu', 'education_level': 'BTECH', 'ranking': 3,
             'description': 'Excellence in engineering education', 'courses_offered': ['B.Tech CS', 'B.Tech Civil', 'B.Tech Chemical'], 
             'admission_requirements': 'JEE Advanced', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '93%'},
            {'name': 'NIT Trichy', 'location': 'Tiruchirappalli, Tamil Nadu', 'education_level': 'BTECH', 'ranking': 4,
             'description': 'Top NIT institution', 'courses_offered': ['B.Tech CS', 'B.Tech ECE', 'B.Tech Mechanical'], 
             'admission_requirements': 'JEE Main', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '90%'},
            {'name': 'NITK Surathkal', 'location': 'Mangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 5,
             'description': 'Top NIT in Karnataka', 'courses_offered': ['B.Tech CS', 'B.Tech ECE', 'B.Tech Mechanical'], 
             'admission_requirements': 'JEE Main', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '88%'},
            {'name': 'RV College of Engineering, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 6,
             'description': 'Top private engineering college in Karnataka', 'courses_offered': ['B.Tech CS', 'B.Tech ECE', 'B.Tech Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '85%'},
            {'name': 'BMS College of Engineering, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 7,
             'description': 'Oldest engineering college in Karnataka', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '80%'},
            {'name': 'PES University, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 8,
             'description': 'Top private university', 'courses_offered': ['B.Tech CS', 'B.Tech IT', 'B.Tech ECE'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹3-4 Lakhs/year', 'placement_rate': '87%'},
            {'name': 'MSRIT, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 9,
             'description': 'Reputed engineering college', 'courses_offered': ['B.Tech CS', 'B.Tech ECE', 'B.Tech Mechanical'], 
             'admission_requirements': 'KCET', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '82%'},
            {'name': 'UVCE, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BTECH', 'ranking': 10,
             'description': 'Government engineering college with excellent reputation', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Civil'], 
             'admission_requirements': 'KCET', 'fee_range': '₹50K-1 Lakh/year', 'placement_rate': '78%'},
            
            # B.E Colleges - Karnataka Focus
            {'name': 'College of Engineering, Guindy', 'location': 'Chennai, Tamil Nadu', 'education_level': 'BE', 'ranking': 1,
             'description': 'Oldest engineering college in India', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'TNEA', 'fee_range': '₹50K-1 Lakh/year', 'placement_rate': '88%'},
            {'name': 'Vellore Institute of Technology', 'location': 'Vellore, Tamil Nadu', 'education_level': 'BE', 'ranking': 2,
             'description': 'Premier private university', 'courses_offered': ['B.Tech CS', 'B.Tech IT', 'B.Tech ECE'], 
             'admission_requirements': 'VITEEE', 'fee_range': '₹5-7 Lakhs/year', 'placement_rate': '90%'},
            {'name': 'SRM Institute of Science and Technology', 'location': 'Chennai, Tamil Nadu', 'education_level': 'BE', 'ranking': 3,
             'description': 'Leading private university', 'courses_offered': ['B.Tech CS', 'B.Tech IT', 'B.Tech ECE'], 
             'admission_requirements': 'SRMJEEE', 'fee_range': '₹3-5 Lakhs/year', 'placement_rate': '82%'},
            {'name': 'Dayananda Sagar College of Engineering, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 4,
             'description': 'Top engineering college in Bangalore', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '80%'},
            {'name': 'Sir M Visvesvaraya Institute of Technology, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 5,
             'description': 'Government engineering college', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET', 'fee_range': '₹50K-1 Lakh/year', 'placement_rate': '75%'},
            {'name': 'Acharya Institute of Technology, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 6,
             'description': 'Well-established engineering college', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '78%'},
            {'name': 'RNS Institute of Technology, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 7,
             'description': 'Quality engineering education', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '76%'},
            {'name': 'Sapthagiri College of Engineering, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 8,
             'description': 'Growing engineering college', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '72%'},
            {'name': 'Bangalore Institute of Technology, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 9,
             'description': 'Established engineering college', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET', 'fee_range': '₹1-2 Lakhs/year', 'placement_rate': '70%'},
            {'name': 'Don Bosco Institute of Technology, Bangalore', 'location': 'Bangalore, Karnataka', 'education_level': 'BE', 'ranking': 10,
             'description': 'Good engineering college with focus on practical learning', 'courses_offered': ['B.E CS', 'B.E ECE', 'B.E Mechanical'], 
             'admission_requirements': 'KCET/COMEDK', 'fee_range': '₹2-3 Lakhs/year', 'placement_rate': '68%'},
        ]
        
        # Clear existing colleges
        College.objects.all().delete()
        
        # Create colleges
        for college_data in colleges_data:
            college, created = College.objects.update_or_create(
                name=college_data['name'],
                defaults=college_data
            )
            if created:
                self.stdout.write(f'Created college: {college.name}')
        
        # Update existing careers with job details
        careers = Career.objects.all()
        job_details_data = {
            'Software Engineer': {
                'responsibilities': [
                    'Design and develop software applications',
                    'Write clean, maintainable code',
                    'Debug and troubleshoot software issues',
                    'Collaborate with cross-functional teams',
                    'Participate in code reviews'
                ],
                'requirements': [
                    'Bachelor\'s degree in Computer Science or related field',
                    'Proficiency in programming languages (Python, Java, C++)',
                    'Problem-solving skills',
                    'Knowledge of software development methodologies',
                    'Experience with version control systems'
                ],
                'work_environment': 'Office-based, remote work options available',
                'career_growth': 'Junior Developer → Senior Developer → Tech Lead → Architect'
            },
            'Data Scientist': {
                'responsibilities': [
                    'Analyze large datasets to extract insights',
                    'Develop machine learning models',
                    'Create data visualizations and reports',
                    'Work with stakeholders to understand business requirements',
                    'Present findings to non-technical audiences'
                ],
                'requirements': [
                    'Bachelor\'s degree in Statistics, Mathematics, or Computer Science',
                    'Strong programming skills (Python, R)',
                    'Knowledge of machine learning algorithms',
                    'Experience with data visualization tools',
                    'Statistical analysis skills'
                ],
                'work_environment': 'Office-based, flexible hours',
                'career_growth': 'Junior Data Scientist → Senior Data Scientist → Lead Data Scientist → Head of Data Science'
            },
            'Doctor': {
                'responsibilities': [
                    'Diagnose and treat illnesses and injuries',
                    'Prescribe medications and treatments',
                    'Perform medical procedures and surgeries',
                    'Monitor patient progress and adjust treatments',
                    'Provide preventive care and health education'
                ],
                'requirements': [
                    'MBBS degree from recognized medical college',
                    'Completion of internship',
                    'Medical council registration',
                    'Strong diagnostic skills',
                    'Empathy and communication skills'
                ],
                'work_environment': 'Hospitals, clinics, private practice',
                'career_growth': 'Junior Doctor → Senior Doctor → Specialist → Department Head'
            }
        }
        
        for career in careers:
            if career.name in job_details_data:
                career.job_details = job_details_data[career.name]
                career.save()
                self.stdout.write(f'Updated job details for: {career.name}')
        
        self.stdout.write(self.style.SUCCESS('Successfully initialized Karnataka-focused colleges and job details!'))
