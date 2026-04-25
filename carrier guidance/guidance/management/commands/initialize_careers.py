from django.core.management.base import BaseCommand
from guidance.models import Career, HigherStudy


class Command(BaseCommand):
    help = 'Initialize the database with career data and higher studies'

    def handle(self, *args, **options):
        self.stdout.write('Initializing career data...')
        
        # Clear existing data
        Career.objects.all().delete()
        HigherStudy.objects.all().delete()
        
        careers_data = [
            {
                'name': 'Software Engineer',
                'description': 'Design, develop, and maintain software applications and systems. Work with programming languages, frameworks, and development tools to create innovative solutions.',
                'tags': ['technology', 'programming', 'problem_solving', 'innovation'],
                'subjects': ['computer_science', 'mathematics'],
                'skills': ['programming', 'problem_solving', 'teamwork', 'critical_thinking'],
                'salary_range': '$70,000 - $150,000',
                'job_outlook': 'Excellent (22% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Computer Science', 'level': 'UG', 'duration': '4 years', 'description': 'Fundamentals of computer science and programming'},
                    {'course_name': 'Master of Software Engineering', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced software development concepts'},
                    {'course_name': 'AWS Certified Developer', 'level': 'CERT', 'duration': '6 months', 'description': 'Cloud development certification'},
                ]
            },
            {
                'name': 'Data Scientist',
                'description': 'Analyze complex data to help organizations make better decisions. Use statistical methods, machine learning, and data visualization techniques.',
                'tags': ['data_analysis', 'statistics', 'machine_learning', 'research'],
                'subjects': ['mathematics', 'statistics', 'computer_science'],
                'skills': ['data_analysis', 'programming', 'statistics', 'critical_thinking'],
                'salary_range': '$85,000 - $170,000',
                'job_outlook': 'Excellent (36% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Statistics', 'level': 'UG', 'duration': '4 years', 'description': 'Statistical theory and applications'},
                    {'course_name': 'Master of Data Science', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced data analysis and machine learning'},
                    {'course_name': 'TensorFlow Developer Certificate', 'level': 'CERT', 'duration': '3 months', 'description': 'Machine learning certification'},
                ]
            },
            {
                'name': 'Doctor',
                'description': 'Diagnose and treat illnesses, promote health and well-being. Work in hospitals, clinics, or private practice.',
                'tags': ['healthcare', 'medicine', 'research', 'helping_others'],
                'subjects': ['biology', 'chemistry', 'physics'],
                'skills': ['critical_thinking', 'communication', 'empathy', 'research'],
                'salary_range': '$200,000 - $500,000',
                'job_outlook': 'Good (7% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Biology', 'level': 'UG', 'duration': '4 years', 'description': 'Biological sciences foundation'},
                    {'course_name': 'Doctor of Medicine (MD)', 'level': 'PG', 'duration': '4 years', 'description': 'Medical degree program'},
                    {'course_name': 'Medical Residency', 'level': 'PG', 'duration': '3-7 years', 'description': 'Specialized medical training'},
                ]
            },
            {
                'name': 'Architect',
                'description': 'Design buildings and structures, combining artistic vision with technical knowledge. Create functional and aesthetically pleasing spaces.',
                'tags': ['design', 'creativity', 'construction', 'arts'],
                'subjects': ['mathematics', 'art', 'physics'],
                'skills': ['design', 'creativity', 'project_management', 'critical_thinking'],
                'salary_range': '$60,000 - $120,000',
                'job_outlook': 'Good (8% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Architecture', 'level': 'UG', 'duration': '5 years', 'description': 'Architectural design and theory'},
                    {'course_name': 'Master of Architecture', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced architectural studies'},
                    {'course_name': 'LEED Certification', 'level': 'CERT', 'duration': '6 months', 'description': 'Green building certification'},
                ]
            },
            {
                'name': 'Lawyer',
                'description': 'Represent clients in legal matters, provide legal advice, and ensure justice is served. Work in law firms, government, or corporate settings.',
                'tags': ['law', 'justice', 'research', 'communication'],
                'subjects': ['english', 'history', 'political_science'],
                'skills': ['communication', 'critical_thinking', 'research', 'negotiation'],
                'salary_range': '$80,000 - $200,000',
                'job_outlook': 'Good (9% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Political Science', 'level': 'UG', 'duration': '4 years', 'description': 'Political systems and theory'},
                    {'course_name': 'Juris Doctor (JD)', 'level': 'PG', 'duration': '3 years', 'description': 'Law degree program'},
                    {'course_name': 'Bar Examination', 'level': 'CERT', 'duration': '3 months', 'description': 'Legal licensing exam'},
                ]
            },
            {
                'name': 'Teacher',
                'description': 'Educate and inspire students, create learning environments, and help shape future generations. Work in schools, colleges, or educational institutions.',
                'tags': ['education', 'teaching', 'communication', 'helping_others'],
                'subjects': ['english', 'mathematics', 'history', 'education'],
                'skills': ['teaching', 'communication', 'patience', 'creativity'],
                'salary_range': '$40,000 - $80,000',
                'job_outlook': 'Good (8% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Education', 'level': 'UG', 'duration': '4 years', 'description': 'Teaching methodologies and practice'},
                    {'course_name': 'Master of Education', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced educational theory'},
                    {'course_name': 'Teaching Certification', 'level': 'CERT', 'duration': '1 year', 'description': 'Professional teaching license'},
                ]
            },
            {
                'name': 'Civil Engineer',
                'description': 'Design and supervise construction of infrastructure projects like roads, bridges, and buildings. Ensure safety and functionality of public works.',
                'tags': ['engineering', 'construction', 'design', 'infrastructure'],
                'subjects': ['mathematics', 'physics', 'chemistry'],
                'skills': ['project_management', 'problem_solving', 'critical_thinking', 'teamwork'],
                'salary_range': '$65,000 - $120,000',
                'job_outlook': 'Good (8% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Civil Engineering', 'level': 'UG', 'duration': '4 years', 'description': 'Civil engineering fundamentals'},
                    {'course_name': 'Master of Civil Engineering', 'level': 'PG', 'duration': '2 years', 'description': 'Specialized civil engineering'},
                    {'course_name': 'PE License', 'level': 'CERT', 'duration': '6 months', 'description': 'Professional engineering license'},
                ]
            },
            {
                'name': 'Mechanical Engineer',
                'description': 'Design and develop mechanical systems and devices. Work with machines, engines, and thermal systems across various industries.',
                'tags': ['engineering', 'design', 'manufacturing', 'innovation'],
                'subjects': ['mathematics', 'physics', 'chemistry'],
                'skills': ['design', 'problem_solving', 'critical_thinking', 'teamwork'],
                'salary_range': '$70,000 - $130,000',
                'job_outlook': 'Good (7% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Mechanical Engineering', 'level': 'UG', 'duration': '4 years', 'description': 'Mechanical engineering principles'},
                    {'course_name': 'Master of Mechanical Engineering', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced mechanical design'},
                    {'course_name': 'SolidWorks Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'CAD software certification'},
                ]
            },
            {
                'name': 'Graphic Designer',
                'description': 'Create visual concepts using computer software or by hand. Communicate ideas through typography, imagery, and color.',
                'tags': ['design', 'creativity', 'arts', 'visual_communication'],
                'subjects': ['art', 'computer_science', 'english'],
                'skills': ['design', 'creativity', 'communication', 'time_management'],
                'salary_range': '$45,000 - $85,000',
                'job_outlook': 'Good (5% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Fine Arts', 'level': 'UG', 'duration': '4 years', 'description': 'Visual arts and design fundamentals'},
                    {'course_name': 'Graphic Design Certificate', 'level': 'CERT', 'duration': '1 year', 'description': 'Professional design skills'},
                    {'course_name': 'Adobe Creative Suite Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'Design software proficiency'},
                ]
            },
            {
                'name': 'Cybersecurity Analyst',
                'description': 'Protect computer systems and networks from cyber threats. Monitor security systems and respond to security breaches.',
                'tags': ['technology', 'security', 'problem_solving', 'research'],
                'subjects': ['computer_science', 'mathematics'],
                'skills': ['problem_solving', 'critical_thinking', 'attention_to_detail', 'communication'],
                'salary_range': '$75,000 - $140,000',
                'job_outlook': 'Excellent (33% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Cybersecurity', 'level': 'UG', 'duration': '4 years', 'description': 'Information security fundamentals'},
                    {'course_name': 'Master of Cybersecurity', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced security concepts'},
                    {'course_name': 'CISSP Certification', 'level': 'CERT', 'duration': '6 months', 'description': 'Security professional certification'},
                ]
            },
            {
                'name': 'AI Engineer',
                'description': 'Design and implement artificial intelligence systems. Work with machine learning, neural networks, and natural language processing.',
                'tags': ['technology', 'artificial_intelligence', 'machine_learning', 'innovation'],
                'subjects': ['computer_science', 'mathematics', 'statistics'],
                'skills': ['programming', 'machine_learning', 'problem_solving', 'research'],
                'salary_range': '$90,000 - $180,000',
                'job_outlook': 'Excellent (40% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Computer Science', 'level': 'UG', 'duration': '4 years', 'description': 'Computer science and AI fundamentals'},
                    {'course_name': 'Master of AI/ML', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced artificial intelligence'},
                    {'course_name': 'Deep Learning Specialization', 'level': 'CERT', 'duration': '4 months', 'description': 'Neural networks and deep learning'},
                ]
            },
            {
                'name': 'Business Analyst',
                'description': 'Analyze business processes and systems to help organizations improve efficiency and effectiveness. Bridge business and IT departments.',
                'tags': ['business', 'analysis', 'communication', 'problem_solving'],
                'subjects': ['business_studies', 'economics', 'mathematics'],
                'skills': ['communication', 'problem_solving', 'critical_thinking', 'project_management'],
                'salary_range': '$65,000 - $120,000',
                'job_outlook': 'Good (14% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Business Administration', 'level': 'UG', 'duration': '4 years', 'description': 'Business management fundamentals'},
                    {'course_name': 'MBA', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced business management'},
                    {'course_name': 'CBAP Certification', 'level': 'CERT', 'duration': '6 months', 'description': 'Business analysis certification'},
                ]
            },
            {
                'name': 'Chartered Accountant',
                'description': 'Manage financial records, prepare tax returns, and provide financial advice. Ensure compliance with financial regulations.',
                'tags': ['finance', 'accounting', 'business', 'analysis'],
                'subjects': ['accounting', 'economics', 'mathematics'],
                'skills': ['attention_to_detail', 'analytical_thinking', 'communication', 'ethics'],
                'salary_range': '$60,000 - $130,000',
                'job_outlook': 'Good (10% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Accounting', 'level': 'UG', 'duration': '4 years', 'description': 'Accounting principles and practices'},
                    {'course_name': 'Master of Accounting', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced accounting concepts'},
                    {'course_name': 'CPA Certification', 'level': 'CERT', 'duration': '1 year', 'description': 'Certified Public Accountant license'},
                ]
            },
            {
                'name': 'Psychologist',
                'description': 'Study human behavior and mental processes. Provide therapy and counseling to help individuals overcome challenges.',
                'tags': ['psychology', 'healthcare', 'research', 'helping_others'],
                'subjects': ['psychology', 'biology', 'statistics'],
                'skills': ['empathy', 'communication', 'research', 'critical_thinking'],
                'salary_range': '$60,000 - $120,000',
                'job_outlook': 'Good (14% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Psychology', 'level': 'UG', 'duration': '4 years', 'description': 'Psychological theories and research'},
                    {'course_name': 'Master of Psychology', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced psychological studies'},
                    {'course_name': 'PhD in Psychology', 'level': 'PHD', 'duration': '5-7 years', 'description': 'Doctoral research in psychology'},
                ]
            },
            {
                'name': 'Journalist',
                'description': 'Research, write, and report news stories. Investigate events and present information to the public through various media channels.',
                'tags': ['writing', 'communication', 'research', 'media'],
                'subjects': ['english', 'history', 'political_science'],
                'skills': ['writing', 'communication', 'research', 'critical_thinking'],
                'salary_range': '$35,000 - $80,000',
                'job_outlook': 'Declining (-2% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Journalism', 'level': 'UG', 'duration': '4 years', 'description': 'Journalism principles and practices'},
                    {'course_name': 'Master of Journalism', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced journalistic skills'},
                    {'course_name': 'AP Style Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'News writing standards'},
                ]
            },
            {
                'name': 'Digital Marketer',
                'description': 'Create and manage online marketing campaigns. Use social media, SEO, and content marketing to promote products and services.',
                'tags': ['marketing', 'technology', 'creativity', 'communication'],
                'subjects': ['business_studies', 'english', 'computer_science'],
                'skills': ['marketing', 'communication', 'creativity', 'data_analysis'],
                'salary_range': '$45,000 - $90,000',
                'job_outlook': 'Excellent (20% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Marketing', 'level': 'UG', 'duration': '4 years', 'description': 'Marketing fundamentals and strategy'},
                    {'course_name': 'Digital Marketing Certificate', 'level': 'CERT', 'duration': '6 months', 'description': 'Online marketing techniques'},
                    {'course_name': 'Google Ads Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'Search engine marketing'},
                ]
            },
            {
                'name': 'Animator',
                'description': 'Create animations for films, games, and advertisements. Use computer software to bring characters and stories to life.',
                'tags': ['arts', 'creativity', 'design', 'technology'],
                'subjects': ['art', 'computer_science', 'english'],
                'skills': ['creativity', 'design', 'attention_to_detail', 'time_management'],
                'salary_range': '$50,000 - $100,000',
                'job_outlook': 'Good (8% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Animation', 'level': 'UG', 'duration': '4 years', 'description': 'Animation principles and techniques'},
                    {'course_name': '3D Animation Certificate', 'level': 'CERT', 'duration': '1 year', 'description': '3D modeling and animation'},
                    {'course_name': 'Maya Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'Professional animation software'},
                ]
            },
            {
                'name': 'Game Developer',
                'description': 'Design and develop video games for various platforms. Create engaging gameplay experiences through programming and design.',
                'tags': ['gaming', 'programming', 'creativity', 'technology'],
                'subjects': ['computer_science', 'mathematics', 'art'],
                'skills': ['programming', 'creativity', 'problem_solving', 'teamwork'],
                'salary_range': '$65,000 - $130,000',
                'job_outlook': 'Excellent (26% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Game Development', 'level': 'UG', 'duration': '4 years', 'description': 'Game design and programming'},
                    {'course_name': 'Unity Certification', 'level': 'CERT', 'duration': '3 months', 'description': 'Game engine proficiency'},
                    {'course_name': 'Unreal Engine Course', 'level': 'CERT', 'duration': '4 months', 'description': 'Advanced game development'},
                ]
            },
            {
                'name': 'Pilot',
                'description': 'Operate aircraft to transport passengers and cargo. Ensure safe flight operations and navigate various weather conditions.',
                'tags': ['aviation', 'travel', 'responsibility', 'technology'],
                'subjects': ['physics', 'mathematics', 'geography'],
                'skills': ['critical_thinking', 'communication', 'decision_making', 'attention_to_detail'],
                'salary_range': '$80,000 - $200,000',
                'job_outlook': 'Good (13% growth)',
                'higher_studies': [
                    {'course_name': 'Bachelor of Aviation', 'level': 'UG', 'duration': '4 years', 'description': 'Aviation science and operations'},
                    {'course_name': 'Commercial Pilot License', 'level': 'CERT', 'duration': '2 years', 'description': 'Professional pilot training'},
                    {'course_name': 'ATP Certificate', 'level': 'CERT', 'duration': '6 months', 'description': 'Airline transport pilot license'},
                ]
            },
            {
                'name': 'Entrepreneur',
                'description': 'Start and manage business ventures. Identify market opportunities and create innovative products or services.',
                'tags': ['entrepreneurship', 'business', 'innovation', 'leadership'],
                'subjects': ['business_studies', 'economics', 'marketing'],
                'skills': ['leadership', 'risk_taking', 'creativity', 'communication'],
                'salary_range': '$50,000 - $500,000+',
                'job_outlook': 'Variable',
                'higher_studies': [
                    {'course_name': 'Bachelor of Business Administration', 'level': 'UG', 'duration': '4 years', 'description': 'Business management fundamentals'},
                    {'course_name': 'MBA', 'level': 'PG', 'duration': '2 years', 'description': 'Advanced business management'},
                    {'course_name': 'Startup Accelerator Program', 'level': 'CERT', 'duration': '3 months', 'description': 'Entrepreneurship training'},
                ]
            }
        ]
        
        created_careers = 0
        created_studies = 0
        
        for career_data in careers_data:
            higher_studies_data = career_data.pop('higher_studies', [])
            
            career = Career.objects.create(**career_data)
            created_careers += 1
            
            for study_data in higher_studies_data:
                HigherStudy.objects.create(career=career, **study_data)
                created_studies += 1
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {created_careers} careers and {created_studies} higher studies'
            )
        )
