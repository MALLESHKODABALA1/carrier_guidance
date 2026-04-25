from django.db import models
from django.contrib.auth.models import User
import json


class Career(models.Model):
    name = models.CharField(max_length=200, unique=True)
    description = models.TextField()
    tags = models.JSONField(default=list, help_text="Tags for matching user interests")
    subjects = models.JSONField(default=list, help_text="Related subjects")
    skills = models.JSONField(default=list, help_text="Required skills")
    salary_range = models.CharField(max_length=100, blank=True)
    job_outlook = models.CharField(max_length=100, blank=True)
    job_details = models.JSONField(default=dict, help_text="Job responsibilities and requirements")
    company_website = models.URLField(blank=True, help_text="Website for companies offering this career")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class College(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)
    education_level = models.CharField(max_length=20, help_text="Education level this college serves")
    ranking = models.PositiveIntegerField(help_text="National ranking")
    description = models.TextField(blank=True)
    courses_offered = models.JSONField(default=list, help_text="List of courses offered")
    admission_requirements = models.TextField(blank=True)
    fee_range = models.CharField(max_length=100, blank=True)
    placement_rate = models.CharField(max_length=50, blank=True)
    website = models.URLField(blank=True)
    is_top_college = models.BooleanField(default=True, help_text="Top 10 college for education level")
    
    def __str__(self):
        return f"{self.name} - {self.education_level} (Rank #{self.ranking})"

    class Meta:
        ordering = ['education_level', 'ranking']


class Company(models.Model):
    """Company model for job recommendations"""
    name = models.CharField(max_length=200)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    industry = models.CharField(max_length=100, help_text="e.g., IT, Healthcare, Finance")
    headquarters = models.CharField(max_length=200, blank=True)
    founded_year = models.PositiveIntegerField(null=True, blank=True)
    employee_count = models.CharField(max_length=50, blank=True, help_text="e.g., 1000-5000, 10000+")
    careers_offered = models.JSONField(default=list, help_text="List of career paths available")
    required_skills = models.JSONField(default=list, help_text="Skills commonly required")
    education_requirements = models.JSONField(default=list, help_text="Education levels preferred")
    salary_range = models.CharField(max_length=100, blank=True, help_text="e.g., 5-10 LPA, 10-20 LPA")
    is_top_company = models.BooleanField(default=True, help_text="Top company in industry")
    linkedin_url = models.URLField(blank=True)
    careers_page = models.URLField(blank=True, help_text="Direct link to careers page")
    
    def __str__(self):
        return f"{self.name} - {self.industry}"
    
    class Meta:
        ordering = ['industry', 'name']


class HigherStudy(models.Model):
    LEVEL_CHOICES = [
        ('UG', 'Undergraduate'),
        ('PG', 'Postgraduate'),
        ('CERT', 'Certification'),
        ('DIPLOMA', 'Diploma'),
        ('PHD', 'PhD'),
    ]
    
    career = models.ForeignKey(Career, on_delete=models.CASCADE, related_name='higher_studies')
    course_name = models.CharField(max_length=200)
    level = models.CharField(max_length=10, choices=LEVEL_CHOICES)
    duration = models.CharField(max_length=50, help_text="e.g., 4 years, 6 months")
    description = models.TextField(blank=True)
    prerequisites = models.TextField(blank=True)
    recommended_colleges = models.ManyToManyField(College, blank=True, related_name='recommended_courses')

    def __str__(self):
        return f"{self.course_name} - {self.career.name}"


class UserProfile(models.Model):
    EDUCATION_CHOICES = [
        ('HIGH_SCHOOL', 'High School'),
        ('BCA', 'Bachelor of Computer Applications (BCA)'),
        ('BTECH', 'Bachelor of Technology (B.Tech)'),
        ('BE', 'Bachelor of Engineering (B.E)'),
        ('UNDERGRADUATE', 'Undergraduate'),
        ('GRADUATE', 'Graduate'),
        ('POSTGRADUATE', 'Postgraduate'),
        ('PHD', 'PhD'),
        ('OTHER', 'Other'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    likes = models.JSONField(default=list, help_text="User interests and preferences")
    subjects = models.JSONField(default=list, help_text="Subjects of interest")
    skills = models.JSONField(default=list, help_text="Current skills")
    education_level = models.CharField(max_length=20, choices=EDUCATION_CHOICES, default='HIGH_SCHOOL')
    career_goals = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


class SavedResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    career = models.ForeignKey(Career, on_delete=models.CASCADE)
    match_score = models.IntegerField(default=0)
    saved_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.career.name} ({self.match_score}%)"

    class Meta:
        unique_together = ['user', 'career']


# Advanced Features Models
class CareerPath(models.Model):
    career = models.ForeignKey('Career', on_delete=models.CASCADE, related_name='career_paths')
    level = models.CharField(max_length=50, help_text="Career level (e.g., Junior, Senior, Lead)")
    years_of_experience = models.PositiveIntegerField(help_text="Typical years of experience for this level")
    responsibilities = models.JSONField(default=list, help_text="Key responsibilities at this level")
    skills_required = models.JSONField(default=list, help_text="Skills needed for this level")
    average_salary = models.CharField(max_length=100, help_text="Average salary range")
    next_level = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='previous_level')
    
    def __str__(self):
        return f"{self.career.name} - {self.level}"
    
    class Meta:
        ordering = ['years_of_experience']


class SkillGap(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skill_gaps')
    career = models.ForeignKey('Career', on_delete=models.CASCADE, related_name='skill_gaps')
    missing_skills = models.JSONField(default=list, help_text="Skills user needs to develop")
    recommended_courses = models.JSONField(default=list, help_text="Recommended courses to fill gaps")
    estimated_learning_time = models.CharField(max_length=100, help_text="Estimated time to acquire skills")
    priority = models.CharField(max_length=20, choices=[
        ('HIGH', 'High Priority'),
        ('MEDIUM', 'Medium Priority'),
        ('LOW', 'Low Priority')
    ])
    
    def __str__(self):
        return f"{self.user.username} - {self.career.name} Skill Gap"


class InterviewQuestion(models.Model):
    career = models.ForeignKey('Career', on_delete=models.CASCADE, related_name='interview_questions')
    question = models.TextField(help_text="Interview question")
    category = models.CharField(max_length=50, choices=[
        ('TECHNICAL', 'Technical'),
        ('BEHAVIORAL', 'Behavioral'),
        ('SITUATIONAL', 'Situational'),
        ('GENERAL', 'General')
    ])
    difficulty = models.CharField(max_length=20, choices=[
        ('EASY', 'Easy'),
        ('MEDIUM', 'Medium'),
        ('HARD', 'Hard')
    ])
    sample_answer = models.TextField(help_text="Sample answer for question")
    tips = models.TextField(blank=True, help_text="Tips for answering this question")
    
    def __str__(self):
        return f"{self.career.name} - {self.category} Question"


class Scholarship(models.Model):
    name = models.CharField(max_length=200)
    provider = models.CharField(max_length=200)
    description = models.TextField()
    eligibility_criteria = models.JSONField(default=list, help_text="Eligibility requirements")
    amount = models.CharField(max_length=100, help_text="Scholarship amount")
    deadline = models.DateField(help_text="Application deadline")
    education_level = models.CharField(max_length=20, help_text="Education level this scholarship applies to")
    location = models.CharField(max_length=100, help_text="Geographic location restriction")
    website = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} - {self.amount}"


class AlumniSuccess(models.Model):
    name = models.CharField(max_length=200)
    career = models.ForeignKey('Career', on_delete=models.CASCADE, related_name='alumni_success_stories')
    college = models.ForeignKey('College', on_delete=models.SET_NULL, null=True, blank=True)
    graduation_year = models.PositiveIntegerField()
    current_position = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    success_story = models.TextField(help_text="Career journey and achievements")
    salary_range = models.CharField(max_length=100)
    linkedin_profile = models.URLField(blank=True)
    photo = models.URLField(blank=True, help_text="Profile photo URL")
    is_featured = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} - {self.current_position}"


class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='resumes')
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    objective = models.TextField(blank=True, help_text="Career objective or summary")
    education = models.JSONField(default=list, help_text="List of education details")
    experience = models.JSONField(default=list, help_text="List of work experience")
    skills = models.JSONField(default=list, help_text="List of technical and soft skills")
    projects = models.JSONField(default=list, help_text="List of academic or personal projects")
    certifications = models.JSONField(default=list, help_text="List of certifications")
    languages = models.JSONField(default=list, help_text="List of languages known")
    achievements = models.JSONField(default=list, help_text="List of achievements and awards")
    hobbies = models.JSONField(default=list, help_text="List of hobbies and interests")
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    portfolio = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True, help_text="Currently active resume")
    
    def __str__(self):
        return f"{self.user.username}'s Resume - {self.full_name}"
    
    class Meta:
        ordering = ['-updated_at']
