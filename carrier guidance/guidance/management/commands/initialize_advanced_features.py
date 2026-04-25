from django.core.management.base import BaseCommand
from guidance.models import Career, College, CareerPath, SkillGap, InterviewQuestion, Scholarship, AlumniSuccess
from django.contrib.auth.models import User
import json
from datetime import date, timedelta


class Command(BaseCommand):
    help = 'Initialize advanced features data for career guidance system'

    def handle(self, *args, **options):
        # Create career paths for Software Engineer
        software_engineer = Career.objects.filter(name='Software Engineer').first()
        if software_engineer:
            career_paths = [
                {
                    'level': 'Junior Developer',
                    'years_of_experience': 0,
                    'responsibilities': [
                        'Write clean, maintainable code',
                        'Debug and fix software issues',
                        'Participate in code reviews',
                        'Learn new technologies',
                        'Collaborate with senior developers'
                    ],
                    'skills_required': ['Python', 'JavaScript', 'Git', 'Problem Solving', 'Communication'],
                    'average_salary': '₹3-6 Lakhs/year'
                },
                {
                    'level': 'Software Engineer',
                    'years_of_experience': 2,
                    'responsibilities': [
                        'Design and implement features',
                        'Mentor junior developers',
                        'Optimize application performance',
                        'Participate in architectural decisions',
                        'Write technical documentation'
                    ],
                    'skills_required': ['Python', 'JavaScript', 'React', 'Database Design', 'System Design'],
                    'average_salary': '₹8-15 Lakhs/year'
                },
                {
                    'level': 'Senior Software Engineer',
                    'years_of_experience': 5,
                    'responsibilities': [
                        'Lead development projects',
                        'Make architectural decisions',
                        'Mentor team members',
                        'Review code and ensure quality',
                        'Collaborate with product managers'
                    ],
                    'skills_required': ['System Architecture', 'Cloud Computing', 'DevOps', 'Leadership', 'Communication'],
                    'average_salary': '₹15-25 Lakhs/year'
                },
                {
                    'level': 'Tech Lead',
                    'years_of_experience': 8,
                    'responsibilities': [
                        'Lead technical teams',
                        'Define technical strategy',
                        'Manage project timelines',
                        'Hire and develop talent',
                        'Ensure technical excellence'
                    ],
                    'skills_required': ['Team Leadership', 'Technical Strategy', 'Project Management', 'Communication', 'Business Acumen'],
                    'average_salary': '₹25-40 Lakhs/year'
                }
            ]
            
            # Clear existing career paths
            CareerPath.objects.filter(career=software_engineer).delete()
            
            # Create career paths
            for i, path_data in enumerate(career_paths):
                path = CareerPath.objects.create(
                    career=software_engineer,
                    **path_data
                )
                if i < len(career_paths) - 1:
                    # Set next level (will be updated after all are created)
                    pass
            
            # Update next_level relationships
            paths = CareerPath.objects.filter(career=software_engineer).order_by('years_of_experience')
            for i in range(len(paths) - 1):
                paths[i].next_level = paths[i + 1]
                paths[i].save()
        
        # Create interview questions
        if software_engineer:
            questions = [
                {
                    'question': 'What is your experience with version control systems like Git?',
                    'category': 'TECHNICAL',
                    'difficulty': 'EASY',
                    'sample_answer': 'I have extensive experience with Git, including branching, merging, pull requests, and resolving conflicts. I use Git daily for code collaboration and version management.',
                    'tips': 'Mention specific Git commands and workflows you\'ve used.'
                },
                {
                    'question': 'Describe a challenging technical problem you solved recently.',
                    'category': 'BEHAVIORAL',
                    'difficulty': 'MEDIUM',
                    'sample_answer': 'Recently, I faced a performance issue in our application. I analyzed the bottleneck, identified inefficient database queries, and optimized them, resulting in a 40% performance improvement.',
                    'tips': 'Use STAR method: Situation, Task, Action, Result.'
                },
                {
                    'question': 'How do you ensure code quality in your projects?',
                    'category': 'SITUATIONAL',
                    'difficulty': 'MEDIUM',
                    'sample_answer': 'I follow coding standards, write unit tests, participate in code reviews, and use static analysis tools. I also document my code and seek feedback from peers.',
                    'tips': 'Mention specific tools and practices you use.'
                },
                {
                    'question': 'Explain difference between SQL and NoSQL databases.',
                    'category': 'TECHNICAL',
                    'difficulty': 'HARD',
                    'sample_answer': 'SQL databases are relational, use structured query language, and are good for complex queries. NoSQL databases are non-relational, offer flexibility, and are better for unstructured data and horizontal scaling.',
                    'tips': 'Provide examples of when to use each type.'
                }
            ]
            
            # Clear existing questions
            InterviewQuestion.objects.filter(career=software_engineer).delete()
            
            # Create questions
            for q_data in questions:
                InterviewQuestion.objects.create(
                    career=software_engineer,
                    **q_data
                )
        
        # Create scholarships for Karnataka students
        scholarships = [
            {
                'name': 'Karnataka State Merit Scholarship',
                'provider': 'Government of Karnataka',
                'description': 'Merit-based scholarship for Karnataka domicile students pursuing undergraduate studies in engineering and computer applications.',
                'eligibility_criteria': [
                    'Karnataka domicile certificate',
                    'Minimum 60% in 12th grade',
                    'Annual family income less than ₹2.5 Lakhs',
                    'Admission in AICTE approved college'
                ],
                'amount': '₹20,000/year',
                'deadline': date.today() + timedelta(days=60),
                'education_level': 'UNDERGRADUATE',
                'location': 'Karnataka',
                'website': 'https://karnataka.gov.in/scholarships'
            },
            {
                'name': 'Christ University Merit Scholarship',
                'provider': 'Christ University',
                'description': 'Merit scholarship for outstanding students in BCA program with excellent academic performance.',
                'eligibility_criteria': [
                    'Minimum 85% in 12th grade',
                    'Admission in Christ University BCA program',
                    'Good academic record in first semester'
                ],
                'amount': '₹25,000 - ₹50,000/year',
                'deadline': date.today() + timedelta(days=45),
                'education_level': 'BCA',
                'location': 'Bangalore',
                'website': 'https://christuniversity.in/scholarships'
            },
            {
                'name': 'RV College Alumni Scholarship',
                'provider': 'RV College Alumni Association',
                'description': 'Scholarship for deserving students from economically weaker backgrounds pursuing engineering at RVCE.',
                'eligibility_criteria': [
                    'Admission in RV College of Engineering',
                    'Annual family income less than ₹3 Lakhs',
                    'Good academic performance',
                    'Karnataka domicile preferred'
                ],
                'amount': '₹30,000/year',
                'deadline': date.today() + timedelta(days=30),
                'education_level': 'BTECH',
                'location': 'Bangalore',
                'website': 'https://rvce.edu.in/alumni-scholarship'
            },
            {
                'name': 'NITK Surathkal Merit Scholarship',
                'provider': 'NITK Alumni Association',
                'description': 'Merit-cum-means scholarship for students at NITK Surathkal based on academic performance and financial need.',
                'eligibility_criteria': [
                    'Admission in NITK Surathkal',
                    'Minimum 75% in previous academic year',
                    'Family income less than ₹4 Lakhs',
                    'Good conduct and attendance'
                ],
                'amount': '₹15,000 - ₹25,000/year',
                'deadline': date.today() + timedelta(days=90),
                'education_level': 'BTECH',
                'location': 'Mangalore',
                'website': 'https://nitk.ac.in/scholarships'
            },
            {
                'name': 'Women in Tech Scholarship',
                'provider': 'Tech Industry Leaders',
                'description': 'Special scholarship for female students pursuing computer science and engineering degrees in Karnataka colleges.',
                'eligibility_criteria': [
                    'Female student',
                    'Admission in CS/IT/CA program',
                    'Minimum 70% in 12th grade',
                    'Interest in technology career'
                ],
                'amount': '₹40,000/year',
                'deadline': date.today() + timedelta(days=75),
                'education_level': 'UNDERGRADUATE',
                'location': 'Karnataka',
                'website': 'https://womenintech.in/scholarships'
            }
        ]
        
        # Clear existing scholarships
        Scholarship.objects.all().delete()
        
        # Create scholarships
        for s_data in scholarships:
            Scholarship.objects.create(**s_data)
        
        # Create alumni success stories
        alumni_stories = [
            {
                'name': 'Priya Sharma',
                'career': software_engineer,
                'college': College.objects.filter(name__contains='Christ University').first(),
                'graduation_year': 2019,
                'current_position': 'Senior Software Engineer',
                'company': 'Microsoft',
                'success_story': 'After graduating from Christ University with a BCA degree, Priya joined Microsoft as a software engineer. She has worked on Azure cloud services and now leads a team of 5 developers. Her journey from a small town to Microsoft headquarters inspires many students.',
                'salary_range': '₹35-45 Lakhs/year',
                'linkedin_profile': 'https://linkedin.com/in/priya-sharma',
                'is_featured': True
            },
            {
                'name': 'Rahul Kumar',
                'career': software_engineer,
                'college': College.objects.filter(name__contains='RV College').first(),
                'graduation_year': 2018,
                'current_position': 'Tech Lead',
                'company': 'Amazon',
                'success_story': 'Rahul graduated from RV College of Engineering and joined Amazon through campus placement. He has contributed to AWS services and now leads development of a critical infrastructure team. His technical expertise and leadership skills have earned him recognition.',
                'salary_range': '₹40-50 Lakhs/year',
                'linkedin_profile': 'https://linkedin.com/in/rahul-kumar',
                'is_featured': True
            },
            {
                'name': 'Anjali Nair',
                'career': software_engineer,
                'college': College.objects.filter(name__contains='NITK').first(),
                'graduation_year': 2020,
                'current_position': 'Software Engineer',
                'company': 'Google',
                'success_story': 'Anjali completed her engineering from NITK Surathkal and joined Google. She works on Android development and has contributed to popular apps. Her passion for mobile development and problem-solving skills have made her a valuable team member.',
                'salary_range': '₹30-40 Lakhs/year',
                'linkedin_profile': 'https://linkedin.com/in/anjali-nair',
                'is_featured': False
            }
        ]
        
        # Clear existing alumni stories
        AlumniSuccess.objects.all().delete()
        
        # Create alumni stories
        for a_data in alumni_stories:
            AlumniSuccess.objects.create(**a_data)
        
        self.stdout.write(self.style.SUCCESS('Successfully initialized advanced features data!'))
        self.stdout.write(self.style.SUCCESS('Created:'))
        self.stdout.write(f'- {CareerPath.objects.count()} career paths')
        self.stdout.write(f'- {InterviewQuestion.objects.count()} interview questions')
        self.stdout.write(f'- {Scholarship.objects.count()} scholarships')
        self.stdout.write(f'- {AlumniSuccess.objects.count()} alumni success stories')
