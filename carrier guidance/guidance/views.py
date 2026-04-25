from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import models
from django.http import JsonResponse
from django.core.paginator import Paginator
from datetime import date
from .models import Career, UserProfile, SavedResult, College, Resume, Company
from .forms import CustomUserCreationForm, UserProfileForm, SearchForm, ResumeForm
from .recommendation_engine import CareerRecommendationEngine


def home(request):
    """Home page view"""
    return render(request, 'guidance/index.html')


def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Create user profile
                UserProfile.objects.create(user=user)
                username = form.cleaned_data.get('username')
                messages.success(request, f'Account created for {username}!')
                login(request, user)
                return redirect('guidance:input_form')
            except Exception as e:
                if 'UNIQUE constraint failed' in str(e) and 'username' in str(e):
                    messages.error(request, 'Username already exists. Please choose a different username.')
                elif 'UNIQUE constraint failed' in str(e) and 'email' in str(e):
                    messages.error(request, 'Email already exists. Please use a different email address.')
                else:
                    messages.error(request, f'Registration failed: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field.title()}: {error}')
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def input_form(request):
    """Input form for user preferences"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your preferences have been saved!')
            return redirect('guidance:results')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'guidance/form.html', {'form': form})


@login_required
def process_data(request):
    """Process user data and redirect to results"""
    if request.method == 'POST':
        try:
            profile = request.user.userprofile
        except UserProfile.DoesNotExist:
            profile = UserProfile.objects.create(user=request.user)

        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your preferences have been saved!')
            return redirect('guidance:results')
        else:
            messages.error(request, 'Please correct the errors below.')
            return render(request, 'guidance/form.html', {'form': form})

    return redirect('guidance:input_form')


@login_required
def results(request):
    """Display career recommendations"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        messages.error(request, 'Please complete your profile first.')
        return redirect('guidance:input_form')

    # Initialize recommendation engine
    engine = CareerRecommendationEngine()
    
    # Get recommendations
    recommendations = engine.get_recommendations(profile, limit=10)
    
    # Get saved results for this user
    saved_career_ids = SavedResult.objects.filter(
        user=request.user
    ).values_list('career_id', flat=True)

    # Get relevant colleges based on education level and career relevance
    colleges = College.objects.filter(education_level=profile.education_level).order_by('ranking')
    
    # Further filter colleges based on career relevance (courses matching career subjects/skills)
    relevant_colleges = []
    
    # Create comprehensive mapping between career subjects/skills and college courses
    subject_to_course_mapping = {
        # Computer & IT related
        'computer_science': ['bca', 'b.sc computer science', 'mca', 'btech computer science', 'be computer science', 'b.sc cs'],
        'programming': ['bca', 'mca', 'btech computer science', 'be computer science', 'b.sc computer science', 'b.sc cs'],
        'machine_learning': ['bca', 'mca', 'btech ai', 'btech computer science', 'b.sc computer science'],
        
        # Mathematics & Statistics
        'mathematics': ['b.sc mathematics', 'bsc mathematics', 'btech mathematics', 'b.com', 'bba'],
        'statistics': ['b.sc statistics', 'bsc statistics', 'btech statistics', 'b.com', 'bba'],
        
        # Arts & Design
        'art': ['bfa', 'bachelor of fine arts', 'ba arts', 'ba fine arts', 'bva'],
        'design': ['bfa', 'bachelor of fine arts', 'ba design', 'bdes', 'bva'],
        'creativity': ['bfa', 'bachelor of fine arts', 'ba arts', 'ba fine arts'],
        
        # Engineering & Physics
        'physics': ['b.sc physics', 'bsc physics', 'btech physics', 'be physics'],
        'engineering': ['btech', 'be', 'b.tech', 'b.e'],
        
        # Business & Commerce
        'business': ['bba', 'b.com', 'bba(it)', 'bba(ca)'],
        'management': ['bba', 'bba(it)', 'bba(ca)', 'mba'],
        
        # Science
        'biology': ['b.sc biology', 'bsc biology', 'b.sc biotechnology'],
        'chemistry': ['b.sc chemistry', 'bsc chemistry', 'b.sc biotechnology'],
        
        # Languages & Communication
        'english': ['ba english', 'ma english', 'ba journalism'],
        'communication': ['ba journalism', 'ba mass communication', 'ba english'],
        
        # Social Sciences
        'economics': ['ba economics', 'b.com', 'bba'],
        'psychology': ['ba psychology', 'bsc psychology'],
        
        # Professional courses
        'accounting': ['b.com', 'bba', 'b.com(ca)'],
        'finance': ['b.com', 'bba', 'bba(ca)', 'bba(finance)'],
        
        # General terms that map to multiple courses
        'research': ['b.sc', 'bsc', 'bca', 'mca', 'btech', 'be'],
        'problem_solving': ['bca', 'b.sc', 'bsc', 'btech', 'be'],
        'attention_to_detail': ['bca', 'b.sc', 'bsc', 'btech', 'be'],
        'time_management': ['bba', 'b.com', 'bca', 'b.sc', 'bsc']
    }
    
    for college in colleges:
        # Get the first recommendation to check career relevance
        if recommendations:
            career = recommendations[0]['career']  # Fixed: access career from dictionary
            career_subjects = set([subject.lower() for subject in career.subjects])
            career_skills = set([skill.lower() for skill in career.skills])
            college_courses = set([course.lower() for course in college.courses_offered])
            
            # Expand career subjects/skills to include related course terms
            expanded_terms = set()
            for term in career_subjects.union(career_skills):
                expanded_terms.add(term)
                if term in subject_to_course_mapping:
                    expanded_terms.update(subject_to_course_mapping[term])
            
            # Check if college offers relevant courses (using expanded terms)
            if expanded_terms.intersection(college_courses):
                relevant_colleges.append(college)
    
    # If no relevant colleges found, show all colleges for the education level
    if not relevant_colleges:
        colleges = College.objects.filter(education_level=profile.education_level).order_by('ranking')
    else:
        colleges = relevant_colleges

    # Get relevant companies based on user profile
    companies = Company.objects.all().order_by('name')
    relevant_companies = []
    
    # Create mapping between user skills/subjects and company requirements
    user_skills_set = set([skill.lower() for skill in profile.skills])
    user_subjects_set = set([subject.lower() for subject in profile.subjects])
    
    # Skill to career mapping
    skill_to_career_mapping = {
        'programming': ['software_engineer', 'web_developer', 'mobile_developer', 'devops_engineer'],
        'data_analysis': ['data_scientist', 'data_analyst', 'business_analyst'],
        'machine_learning': ['ai_engineer', 'data_scientist', 'machine_learning_engineer'],
        'design': ['graphic_designer', 'ux_designer', 'ui_designer', 'creative_director'],
        'creativity': ['graphic_designer', 'animator', 'creative_director', 'video_editor'],
        'art': ['animator', 'graphic_designer', 'vfx_artist'],
        'animation': ['animator', 'vfx_artist', 'video_editor'],
        'finance': ['financial_analyst', 'accountant', 'financial_advisor'],
        'accounting': ['accountant', 'financial_analyst'],
        'business_analysis': ['business_analyst', 'management_consultant', 'product_manager'],
        'communication': ['hr_manager', 'marketing_manager', 'business_analyst'],
        'management': ['project_manager', 'operations_manager', 'product_manager', 'management_consultant'],
        'engineering': ['mechanical_engineer', 'civil_engineer', 'electrical_engineer', 'design_engineer'],
        'healthcare': ['doctor', 'nurse', 'healthcare_administrator', 'medical_officer'],
        'teaching': ['teacher', 'trainer']
    }
    
    # Filter companies based on user profile
    for company in companies:
        company_careers = set([career.lower() for career in company.careers_offered])
        company_skills = set([skill.lower() for skill in company.required_skills])
        company_education = set([edu.lower() for edu in company.education_requirements])
        
        # Check education match
        education_match = profile.education_level.lower() in company_education
        
        # Check skills match
        skills_match = len(user_skills_set.intersection(company_skills)) >= 2
        
        # Check career interests based on skills
        career_interests = set()
        for skill in user_skills_set:
            if skill in skill_to_career_mapping:
                career_interests.update(skill_to_career_mapping[skill])
        
        career_match = len(career_interests.intersection(company_careers)) >= 1
        
        # Include company if at least 2 criteria match
        match_score = sum([education_match, skills_match, career_match])
        if match_score >= 2:
            relevant_companies.append((company, match_score))
    
    # Sort by match score and limit to top 6
    if relevant_companies:
        relevant_companies.sort(key=lambda x: x[1], reverse=True)
        companies = [company for company, score in relevant_companies[:6]]
    else:
        companies = Company.objects.filter(is_top_company=True).order_by('name')[:6]

    context = {
        'recommendations': recommendations,
        'saved_career_ids': saved_career_ids,
        'profile': profile,
        'colleges': colleges,
        'companies': companies
    }

    return render(request, 'guidance/result.html', context)


@login_required
def career_detail(request, career_id):
    """Detailed view for a specific career"""
    career = get_object_or_404(Career, id=career_id)
    
    # Initialize recommendation engine
    engine = CareerRecommendationEngine()
    
    try:
        profile = request.user.userprofile
        score = engine.calculate_hybrid_score(profile, career)
        roadmap = engine.get_career_roadmap(career)
    except UserProfile.DoesNotExist:
        score = 0
        roadmap = engine.get_career_roadmap(career)
        profile = None

    # Check if this career is saved by the user
    is_saved = SavedResult.objects.filter(
        user=request.user, 
        career=career
    ).exists()

    # Get relevant colleges based on the specific career
    colleges = College.objects.all().order_by('ranking')
    
    # Filter colleges based on career relevance (courses matching career subjects/skills)
    relevant_colleges = []
    career_subjects = set([subject.lower() for subject in career.subjects])
    career_skills = set([skill.lower() for skill in career.skills])
    
    # Create comprehensive mapping between career subjects/skills and college courses
    subject_to_course_mapping = {
        # Computer & IT related
        'computer_science': ['bca', 'b.sc computer science', 'mca', 'btech computer science', 'be computer science', 'b.sc cs'],
        'programming': ['bca', 'mca', 'btech computer science', 'be computer science', 'b.sc computer science', 'b.sc cs'],
        'machine_learning': ['bca', 'mca', 'btech ai', 'btech computer science', 'b.sc computer science'],
        
        # Mathematics & Statistics
        'mathematics': ['b.sc mathematics', 'bsc mathematics', 'btech mathematics', 'b.com', 'bba'],
        'statistics': ['b.sc statistics', 'bsc statistics', 'btech statistics', 'b.com', 'bba'],
        
        # Arts & Design
        'art': ['bfa', 'bachelor of fine arts', 'ba arts', 'ba fine arts', 'bva'],
        'design': ['bfa', 'bachelor of fine arts', 'ba design', 'bdes', 'bva'],
        'creativity': ['bfa', 'bachelor of fine arts', 'ba arts', 'ba fine arts'],
        
        # Engineering & Physics
        'physics': ['b.sc physics', 'bsc physics', 'btech physics', 'be physics'],
        'engineering': ['btech', 'be', 'b.tech', 'b.e'],
        
        # Business & Commerce
        'business': ['bba', 'b.com', 'bba(it)', 'bba(ca)'],
        'management': ['bba', 'bba(it)', 'bba(ca)', 'mba'],
        
        # Science
        'biology': ['b.sc biology', 'bsc biology', 'b.sc biotechnology'],
        'chemistry': ['b.sc chemistry', 'bsc chemistry', 'b.sc biotechnology'],
        
        # Languages & Communication
        'english': ['ba english', 'ma english', 'ba journalism'],
        'communication': ['ba journalism', 'ba mass communication', 'ba english'],
        
        # Social Sciences
        'economics': ['ba economics', 'b.com', 'bba'],
        'psychology': ['ba psychology', 'bsc psychology'],
        
        # Professional courses
        'accounting': ['b.com', 'bba', 'b.com(ca)'],
        'finance': ['b.com', 'bba', 'bba(ca)', 'bba(finance)'],
        
        # General terms that map to multiple courses
        'research': ['b.sc', 'bsc', 'bca', 'mca', 'btech', 'be'],
        'problem_solving': ['bca', 'b.sc', 'bsc', 'btech', 'be'],
        'attention_to_detail': ['bca', 'b.sc', 'bsc', 'btech', 'be'],
        'time_management': ['bba', 'b.com', 'bca', 'b.sc', 'bsc']
    }
    
    # Expand career subjects/skills to include related course terms
    expanded_terms = set()
    for term in career_subjects.union(career_skills):
        expanded_terms.add(term)
        if term in subject_to_course_mapping:
            expanded_terms.update(subject_to_course_mapping[term])
    
    for college in colleges:
        college_courses = set([course.lower() for course in college.courses_offered])
        
        # Check if college offers relevant courses (using expanded terms)
        if expanded_terms.intersection(college_courses):
            relevant_colleges.append(college)
    
    # If no relevant colleges found, show all colleges
    if not relevant_colleges:
        colleges = College.objects.all().order_by('ranking')
    else:
        colleges = relevant_colleges

    # Get relevant companies based on career
    companies = Company.objects.all().order_by('name')
    
    # Filter companies based on career relevance (careers/skills matching)
    relevant_companies = []
    
    # Create mapping between career and company requirements
    career_to_company_mapping = {
        # IT/Software careers
        'software_engineer': ['software_engineer', 'software_developer', 'system_engineer'],
        'data_scientist': ['data_scientist', 'data_analyst'],
        'ai_engineer': ['ai_engineer', 'machine_learning_engineer'],
        'web_developer': ['software_engineer', 'web_developer'],
        'mobile_developer': ['software_engineer', 'mobile_developer'],
        'devops_engineer': ['devops_engineer', 'cloud_engineer'],
        'cloud_engineer': ['cloud_engineer', 'devops_engineer'],
        
        # Business/Finance careers
        'business_analyst': ['business_analyst', 'management_consultant'],
        'financial_analyst': ['financial_analyst', 'financial_advisor', 'tax_consultant'],
        'accountant': ['accountant', 'financial_analyst'],
        
        # Design/Creative careers
        'graphic_designer': ['graphic_designer', 'ux_designer', 'creative_director'],
        'ui_designer': ['ux_designer', 'graphic_designer'],
        'ux_designer': ['ux_designer', 'graphic_designer'],
        'animator': ['animator', 'vfx_artist', 'graphic_designer'],
        'video_editor': ['video_editor', 'vfx_artist'],
        
        # Healthcare careers
        'doctor': ['doctor', 'medical_officer'],
        'nurse': ['nurse', 'medical_officer'],
        'healthcare_administrator': ['healthcare_administrator'],
        
        # Engineering careers
        'mechanical_engineer': ['mechanical_engineer', 'design_engineer', 'production_engineer'],
        'civil_engineer': ['civil_engineer', 'design_engineer'],
        'electrical_engineer': ['electrical_engineer', 'network_engineer'],
        
        # Management careers
        'project_manager': ['project_manager', 'operations_manager', 'management_consultant'],
        'product_manager': ['product_manager', 'business_analyst'],
        'operations_manager': ['operations_manager', 'project_manager'],
        
        # General careers
        'marketing_manager': ['marketing_manager', 'business_analyst'],
        'hr_manager': ['hr_manager', 'business_analyst'],
        'teacher': ['teacher', 'trainer'],
        'architect': ['architect', 'design_engineer']
    }
    
    # Check if career name matches any company career offerings
    career_name_lower = career.name.lower()
    career_name_underscore = career_name_lower.replace(' ', '_')
    for company in companies:
        company_careers = set([career.lower() for career in company.careers_offered])
        
        # Direct career match (try both space and underscore versions)
        if career_name_lower in company_careers or career_name_underscore in company_careers:
            relevant_companies.append(company)
            continue
            
        # Check mapped careers
        if career_name_lower in career_to_company_mapping:
            mapped_careers = career_to_company_mapping[career_name_lower]
            if any(mapped_career in company_careers for mapped_career in mapped_careers):
                relevant_companies.append(company)
                continue
        
        # Check if career skills match company required skills
        career_skills_set = set([skill.lower() for skill in career.skills])
        company_skills_set = set([skill.lower() for skill in company.required_skills])
        
        # If at least 2 skills match, include the company
        if len(career_skills_set.intersection(company_skills_set)) >= 2:
            relevant_companies.append(company)
    
    # If no relevant companies found, show top companies
    if not relevant_companies:
        companies = Company.objects.filter(is_top_company=True).order_by('name')[:6]
    else:
        companies = relevant_companies[:6]  # Limit to 6 companies

    context = {
        'career': career,
        'score': score,
        'roadmap': roadmap,
        'is_saved': is_saved,
        'user_profile': profile,
        'colleges': colleges,
        'companies': companies
    }

    return render(request, 'guidance/career_detail.html', context)


@login_required
def save_result(request, career_id):
    """Save a career recommendation"""
    if request.method == 'POST':
        career = get_object_or_404(Career, id=career_id)
        
        try:
            profile = request.user.userprofile
            engine = CareerRecommendationEngine()
            score = engine.calculate_hybrid_score(profile, career)
            
            # Create or update saved result
            saved_result, created = SavedResult.objects.update_or_create(
                user=request.user,
                career=career,
                defaults={'match_score': score}
            )
            
            if created:
                messages.success(request, f'{career.name} has been saved to your profile!')
            else:
                messages.info(request, f'{career.name} is already in your saved results.')
                
        except UserProfile.DoesNotExist:
            messages.error(request, 'Please complete your profile first.')

        return redirect('guidance:results')
    
    return redirect('guidance:results')


@login_required
def unsave_result(request, career_id):
    """Remove a saved career recommendation"""
    if request.method == 'POST':
        career = get_object_or_404(Career, id=career_id)
        
        try:
            saved_result = SavedResult.objects.get(
                user=request.user,
                career=career
            )
            saved_result.delete()
            messages.success(request, f'{career.name} has been removed from your saved results.')
        except SavedResult.DoesNotExist:
            messages.error(request, 'This career was not in your saved results.')

        return redirect('guidance:saved_results')
    
    return redirect('guidance:saved_results')


@login_required
def saved_results(request):
    """Display saved career recommendations"""
    saved_results = SavedResult.objects.filter(
        user=request.user
    ).select_related('career').order_by('-match_score')

    # Pagination
    paginator = Paginator(saved_results, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'guidance/saved_results.html', {'page_obj': page_obj})


def search_careers(request):
    """Search and filter careers"""
    form = SearchForm(request.GET or None)
    careers = Career.objects.all()
    query = request.GET.get('query', '')

    if query:
        query = query.lower()
        careers = careers.filter(
            models.Q(name__icontains=query) |
            models.Q(description__icontains=query)
        )

    # Filter by skills
    skills_filter = request.GET.getlist('skills_filter')
    if skills_filter:
        career_ids = []
        for career in careers:
            career_skills = [skill.lower() for skill in career.skills]
            if any(skill.lower() in career_skills for skill in skills_filter):
                career_ids.append(career.id)
        careers = Career.objects.filter(id__in=career_ids)

    # Pagination
    paginator = Paginator(careers, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'page_obj': page_obj,
        'query': query,
        'skills_filter': skills_filter
    }

    return render(request, 'guidance/search.html', context)


@login_required
def profile(request):
    """View and edit user profile"""
    try:
        profile = request.user.userprofile
    except UserProfile.DoesNotExist:
        profile = UserProfile.objects.create(user=request.user)

    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('guidance:profile')
    else:
        form = UserProfileForm(instance=profile)

    # Get saved results count
    saved_count = SavedResult.objects.filter(user=request.user).count()

    context = {
        'form': form,
        'profile': profile,
        'saved_count': saved_count
    }

    return render(request, 'guidance/profile.html', context)


def about(request):
    """About page"""
    return render(request, 'guidance/about.html')


def api_career_suggestions(request):
    """API endpoint for career suggestions (AJAX)"""
    query = request.GET.get('q', '').lower()
    if len(query) < 2:
        return JsonResponse({'suggestions': []})

    careers = Career.objects.filter(
        models.Q(name__icontains=query) |
        models.Q(tags__icontains=query)
    ).values_list('name', flat=True)[:10]

    return JsonResponse({'suggestions': list(careers)})


@login_required
def scholarship_finder(request):
    """Scholarship finder page"""
    from .models import Scholarship
    
    scholarships = Scholarship.objects.filter(is_active=True).order_by('deadline')
    
    # Get featured scholarships
    featured_scholarships = scholarships.filter(is_active=True)[:4]
    
    # Filter scholarships based on query parameters
    education_level = request.GET.get('education_level', '')
    location = request.GET.get('location', '')
    amount = request.GET.get('amount', '')
    
    if education_level:
        scholarships = scholarships.filter(education_level__icontains=education_level)
    
    if location:
        scholarships = scholarships.filter(location__icontains=location)
    
    if amount:
        if amount == '0-50000':
            scholarships = scholarships.filter(amount__regex=r'^₹[0-9]{1,2},000')
        elif amount == '50000-100000':
            scholarships = scholarships.filter(amount__regex=r'^₹[5-9][0-9],000|₹1,00,000')
        elif amount == '100000+':
            scholarships = scholarships.filter(amount__regex=r'₹[1-9][0-9]{2},000|₹[1-9],[0-9]{3},000')
    
    context = {
        'scholarships': scholarships,
        'featured_scholarships': featured_scholarships,
        'today': date.today()
    }
    
    return render(request, 'guidance/scholarship_finder.html', context)


@login_required
def career_path_view(request, career_id):
    """Career path visualization page"""
    career = get_object_or_404(Career, id=career_id)
    
    try:
        from .models import CareerPath, InterviewQuestion, AlumniSuccess
        
        # Get career paths
        career_paths = CareerPath.objects.filter(career=career).order_by('years_of_experience')
        
        # Get interview questions grouped by category
        interview_questions = {}
        for category in ['TECHNICAL', 'BEHAVIORAL', 'SITUATIONAL', 'GENERAL']:
            interview_questions[category.lower()] = {
                'category': category,
                'questions': InterviewQuestion.objects.filter(
                    career=career, 
                    category=category
                ).order_by('difficulty')
            }
        
        # Get alumni success stories
        alumni_stories = AlumniSuccess.objects.filter(
            career=career
        ).order_by('-is_featured', 'graduation_year')
        
        # Get skill gap analysis for this user
        skill_gap = None
        try:
            from .models import SkillGap
            skill_gap = SkillGap.objects.filter(
                user=request.user, 
                career=career
            ).first()
        except:
            pass
        
        context = {
            'career': career,
            'career_paths': career_paths,
            'interview_questions': interview_questions,
            'alumni_stories': alumni_stories,
            'skill_gap': skill_gap
        }
        
        return render(request, 'guidance/career_path.html', context)
        
    except ImportError:
        # If advanced models are not available, show a simple message
        context = {
            'career': career,
            'career_paths': [],
            'interview_questions': {},
            'alumni_stories': [],
            'skill_gap': None
        }
        return render(request, 'guidance/career_path.html', context)


@login_required
def interview_preparation(request):
    """Interview preparation page"""
    from .models import InterviewQuestion, Career
    
    # Get all careers for filtering
    careers = Career.objects.all()
    
    # Get filter parameters
    career_id = request.GET.get('career', '')
    category = request.GET.get('category', '')
    difficulty = request.GET.get('difficulty', '')
    
    # Get interview questions
    questions = InterviewQuestion.objects.all()
    
    # Apply filters
    if career_id:
        questions = questions.filter(career_id=career_id)
    
    if category:
        questions = questions.filter(category=category.upper())
    
    if difficulty:
        questions = questions.filter(difficulty=difficulty.upper())
    
    # Group questions by category for display
    questions_by_category = {}
    for cat in ['TECHNICAL', 'BEHAVIORAL', 'SITUATIONAL', 'GENERAL']:
        questions_by_category[cat] = questions.filter(category=cat)
    
    context = {
        'careers': careers,
        'questions_by_category': questions_by_category,
        'selected_career': career_id,
        'selected_category': category,
        'selected_difficulty': difficulty
    }
    
    return render(request, 'guidance/interview_preparation.html', context)


@login_required
def skill_gap_analysis(request):
    """Skill gap analysis page"""
    from .models import SkillGap, Career
    
    # Get all careers
    careers = Career.objects.all()
    
    # Get filter parameters
    career_id = request.GET.get('career', '')
    
    # Get skill gaps for this user
    skill_gaps = SkillGap.objects.filter(user=request.user)
    
    if career_id:
        skill_gaps = skill_gaps.filter(career_id=career_id)
    
    context = {
        'careers': careers,
        'skill_gaps': skill_gaps,
        'selected_career': career_id
    }
    
    return render(request, 'guidance/skill_gap_analysis.html', context)


@login_required
def alumni_success_stories(request):
    """Alumni success stories page"""
    from .models import AlumniSuccess, Career, College
    
    # Get all careers
    careers = Career.objects.all()
    
    # Get filter parameters
    career_id = request.GET.get('career', '')
    college_id = request.GET.get('college', '')
    
    # Get alumni stories
    alumni_stories = AlumniSuccess.objects.all()
    
    if career_id:
        alumni_stories = alumni_stories.filter(career_id=career_id)
    
    if college_id:
        alumni_stories = alumni_stories.filter(college_id=college_id)
    
    context = {
        'careers': careers,
        'alumni_stories': alumni_stories,
        'selected_career': career_id,
        'selected_college': college_id
    }
    
    return render(request, 'guidance/alumni_success_stories.html', context)


@login_required
def resume_builder(request):
    """Resume builder form view"""
    if request.method == 'POST':
        try:
            # Process form data
            resume_data = {
                'full_name': request.POST.get('full_name', ''),
                'email': request.POST.get('email', ''),
                'phone': request.POST.get('phone', ''),
                'address': request.POST.get('address', ''),
                'objective': request.POST.get('objective', ''),
                'linkedin': request.POST.get('linkedin', ''),
                'github': request.POST.get('github', ''),
                'portfolio': request.POST.get('portfolio', ''),
            }
            
            # Process education data
            education_institutions = request.POST.getlist('education_institution[]')
            education_degrees = request.POST.getlist('education_degree[]')
            education_fields = request.POST.getlist('education_field[]')
            education_starts = request.POST.getlist('education_start[]')
            education_ends = request.POST.getlist('education_end[]')
            education_grades = request.POST.getlist('education_grade[]')
            
            education_list = []
            for i in range(len(education_institutions)):
                if education_institutions[i].strip():
                    education_list.append({
                        'institution': education_institutions[i],
                        'degree': education_degrees[i] if i < len(education_degrees) else '',
                        'field': education_fields[i] if i < len(education_fields) else '',
                        'start': education_starts[i] if i < len(education_starts) else '',
                        'end': education_ends[i] if i < len(education_ends) else '',
                        'grade': education_grades[i] if i < len(education_grades) else ''
                    })
            
            # Process experience data
            exp_companies = request.POST.getlist('exp_company[]')
            exp_positions = request.POST.getlist('exp_position[]')
            exp_starts = request.POST.getlist('exp_start[]')
            exp_ends = request.POST.getlist('exp_end[]')
            exp_locations = request.POST.getlist('exp_location[]')
            exp_descriptions = request.POST.getlist('exp_description[]')
            
            experience_list = []
            for i in range(len(exp_companies)):
                if exp_companies[i].strip():
                    experience_list.append({
                        'company': exp_companies[i],
                        'position': exp_positions[i] if i < len(exp_positions) else '',
                        'start': exp_starts[i] if i < len(exp_starts) else '',
                        'end': exp_ends[i] if i < len(exp_ends) else '',
                        'location': exp_locations[i] if i < len(exp_locations) else '',
                        'description': exp_descriptions[i] if i < len(exp_descriptions) else ''
                    })
            
            # Process project data
            project_names = request.POST.getlist('project_name[]')
            project_techs = request.POST.getlist('project_tech[]')
            project_descriptions = request.POST.getlist('project_description[]')
            
            projects_list = []
            for i in range(len(project_names)):
                if project_names[i].strip():
                    projects_list.append({
                        'name': project_names[i],
                        'technologies': project_techs[i] if i < len(project_techs) else '',
                        'description': project_descriptions[i] if i < len(project_descriptions) else ''
                    })
            
            # Process skills
            technical_skills = [skill.strip() for skill in request.POST.get('technical_skills', '').split(',') if skill.strip()]
            soft_skills = [skill.strip() for skill in request.POST.get('soft_skills', '').split(',') if skill.strip()]
            skills_dict = {}
            if technical_skills:
                skills_dict['Technical'] = technical_skills
            if soft_skills:
                skills_dict['Soft Skills'] = soft_skills
            
            # Process other fields
            certifications = [cert.strip() for cert in request.POST.get('certifications', '').split('\n') if cert.strip()]
            languages = [lang.strip() for lang in request.POST.get('languages', '').split('\n') if lang.strip()]
            achievements = [achievement.strip() for achievement in request.POST.get('achievements', '').split('\n') if achievement.strip()]
            hobbies = [hobby.strip() for hobby in request.POST.get('hobbies', '').split(',') if hobby.strip()]
            
            # Create or update resume
            resume, created = Resume.objects.update_or_create(
                user=request.user,
                defaults={
                    **resume_data,
                    'education': education_list,
                    'experience': experience_list,
                    'skills': skills_dict,
                    'projects': projects_list,
                    'certifications': certifications,
                    'languages': languages,
                    'achievements': achievements,
                    'hobbies': hobbies,
                    'is_active': True
                }
            )
            
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({
                    'success': True,
                    'redirect_url': f'/resume/preview/{resume.id}/'
                })
            else:
                return redirect('guidance:resume_preview', resume_id=resume.id)
                
        except Exception as e:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'error': str(e)})
            else:
                messages.error(request, f'Error saving resume: {str(e)}')
    
    # Get existing resume if any
    existing_resume = Resume.objects.filter(user=request.user, is_active=True).first()
    
    # Prepare context with existing data
    context = {
        'resume': existing_resume
    }
    
    return render(request, 'guidance/resume_builder.html', context)


@login_required
def resume_preview(request, resume_id):
    """Resume preview view"""
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    
    context = {
        'resume': resume
    }
    
    return render(request, 'guidance/resume_preview.html', context)


@login_required
def save_resume(request):
    """Save resume via AJAX"""
    if request.method == 'POST':
        try:
            # This is handled in resume_builder view
            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})


@login_required
def my_resumes(request):
    """View all user resumes"""
    resumes = Resume.objects.filter(user=request.user).order_by('-updated_at')
    
    context = {
        'resumes': resumes
    }
    
    return render(request, 'guidance/my_resumes.html', context)
