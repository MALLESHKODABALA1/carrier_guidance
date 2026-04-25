from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile, Career, Resume


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "password1", "password2")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        if commit:
            user.save()
        return user


class UserProfileForm(forms.ModelForm):
    # Common interests/likes options
    INTEREST_CHOICES = [
        ('technology', 'Technology'),
        ('science', 'Science'),
        ('mathematics', 'Mathematics'),
        ('arts', 'Arts'),
        ('music', 'Music'),
        ('sports', 'Sports'),
        ('reading', 'Reading'),
        ('writing', 'Writing'),
        ('gaming', 'Gaming'),
        ('travel', 'Travel'),
        ('photography', 'Photography'),
        ('cooking', 'Cooking'),
        ('gardening', 'Gardening'),
        ('fitness', 'Fitness'),
        ('meditation', 'Meditation'),
        ('volunteering', 'Volunteering'),
        ('entrepreneurship', 'Entrepreneurship'),
        ('research', 'Research'),
        ('teaching', 'Teaching'),
        ('leadership', 'Leadership'),
    ]

    # Subject choices
    SUBJECT_CHOICES = [
        ('computer_science', 'Computer Science'),
        ('mathematics', 'Mathematics'),
        ('physics', 'Physics'),
        ('chemistry', 'Chemistry'),
        ('biology', 'Biology'),
        ('english', 'English'),
        ('history', 'History'),
        ('geography', 'Geography'),
        ('economics', 'Economics'),
        ('business_studies', 'Business Studies'),
        ('accounting', 'Accounting'),
        ('psychology', 'Psychology'),
        ('sociology', 'Sociology'),
        ('philosophy', 'Philosophy'),
        ('art', 'Art'),
        ('music', 'Music'),
        ('physical_education', 'Physical Education'),
        ('environmental_science', 'Environmental Science'),
        ('statistics', 'Statistics'),
        ('literature', 'Literature'),
    ]

    # Skill choices
    SKILL_CHOICES = [
        ('programming', 'Programming'),
        ('data_analysis', 'Data Analysis'),
        ('communication', 'Communication'),
        ('leadership', 'Leadership'),
        ('problem_solving', 'Problem Solving'),
        ('creativity', 'Creativity'),
        ('critical_thinking', 'Critical Thinking'),
        ('teamwork', 'Teamwork'),
        ('time_management', 'Time Management'),
        ('project_management', 'Project Management'),
        ('writing', 'Writing'),
        ('public_speaking', 'Public Speaking'),
        ('research', 'Research'),
        ('design', 'Design'),
        ('marketing', 'Marketing'),
        ('sales', 'Sales'),
        ('negotiation', 'Negotiation'),
        ('foreign_languages', 'Foreign Languages'),
        ('teaching', 'Teaching'),
        ('mentoring', 'Mentoring'),
    ]

    likes = forms.MultipleChoiceField(
        choices=INTEREST_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        help_text="Select your interests and hobbies"
    )

    subjects = forms.MultipleChoiceField(
        choices=SUBJECT_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        help_text="Select subjects you're interested in"
    )

    skills = forms.MultipleChoiceField(
        choices=SKILL_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False,
        help_text="Select your current skills"
    )

    education_level = forms.ChoiceField(
        choices=UserProfile.EDUCATION_CHOICES,
        widget=forms.Select,
        required=True
    )

    career_goals = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe your career goals and aspirations...'}),
        required=False,
        help_text="Optional: Tell us about your career goals"
    )

    class Meta:
        model = UserProfile
        fields = ['likes', 'subjects', 'skills', 'education_level', 'career_goals']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name not in ['likes', 'subjects', 'skills']:
                field.widget.attrs['class'] = 'form-control'


class SearchForm(forms.Form):
    query = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search careers...',
            'autofocus': True
        }),
        required=False
    )
    
    education_filter = forms.ChoiceField(
        choices=[('', 'All Levels')] + UserProfile.EDUCATION_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )
    
    skills_filter = forms.MultipleChoiceField(
        choices=[],
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Get all unique skills from careers
        all_skills = set()
        for career in Career.objects.all():
            all_skills.update(career.skills)
        
        self.fields['skills_filter'].choices = [(skill, skill.replace('_', ' ').title()) for skill in sorted(all_skills)]


class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['full_name', 'email', 'phone', 'address', 'objective', 'linkedin', 'github', 'portfolio']
        widgets = {
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'John Doe'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'john@example.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 98765 43210'}),
            'address': forms.Textarea(attrs={'rows': 2, 'class': 'form-control', 'placeholder': '123 Main St, City, State 12345'}),
            'objective': forms.Textarea(attrs={'rows': 4, 'class': 'form-control', 'placeholder': 'Write a brief career objective or professional summary...'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://linkedin.com/in/johndoe'}),
            'github': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://github.com/johndoe'}),
            'portfolio': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://johndoe.com'}),
        }
