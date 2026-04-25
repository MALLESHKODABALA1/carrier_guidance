import json
import numpy as np
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics.pairwise import cosine_similarity
from django.db import models
from .models import Career, UserProfile


class CareerRecommendationEngine:
    def __init__(self):
        self.ml_binarizer = None
        self.ml_model = None
        self.is_trained = False

    def normalize_input(self, input_list):
        """Normalize input by converting to lowercase and stripping whitespace"""
        if not input_list:
            return []
        return [item.lower().strip() for item in input_list if item and item.strip()]

    def calculate_tag_score(self, user_profile, career):
        """Calculate basic tag-based matching score"""
        score = 0
        
        # Normalize user inputs
        user_likes = self.normalize_input(user_profile.likes)
        user_subjects = self.normalize_input(user_profile.subjects)
        user_skills = self.normalize_input(user_profile.skills)
        
        # Normalize career data
        career_tags = self.normalize_input(career.tags)
        career_subjects = self.normalize_input(career.subjects)
        career_skills = self.normalize_input(career.skills)
        
        # Calculate matches
        like_matches = len(set(user_likes) & set(career_tags))
        subject_matches = len(set(user_subjects) & set(career_subjects))
        skill_matches = len(set(user_skills) & set(career_skills))
        
        # Weight the matches (likes are most important, then subjects, then skills)
        score = (like_matches * 3) + (subject_matches * 2) + (skill_matches * 1)
        
        return score

    def calculate_hybrid_score(self, user_profile, career):
        """Calculate hybrid score combining tag matching and ML prediction"""
        # Tag-based score (70% weight)
        tag_score = self.calculate_tag_score(user_profile, career)
        
        # ML prediction score (30% weight) if model is trained
        ml_score = 0
        if self.is_trained and self.ml_model:
            try:
                ml_score = self.predict_ml_score(user_profile, career)
            except:
                ml_score = 0
        
        # Combine scores
        total_score = (tag_score * 0.7) + (ml_score * 0.3)
        
        # Normalize to percentage (0-100)
        max_possible_score = len(user_profile.likes) * 3 + len(user_profile.subjects) * 2 + len(user_profile.skills) * 1
        if max_possible_score > 0:
            normalized_score = min(100, (total_score / max_possible_score) * 100)
        else:
            normalized_score = 0
            
        return round(normalized_score, 2)

    def train_ml_model(self):
        """Train ML model using existing career data"""
        try:
            careers = Career.objects.all()
            if len(careers) < 10:
                return False  # Not enough data to train

            # Prepare training data
            X = []
            y = []

            for career in careers:
                # Create features from career data
                features = []
                features.extend(career.tags or [])
                features.extend(career.subjects or [])
                features.extend(career.skills or [])
                
                X.append(features)
                y.append(career.name)

            # Create binarizer
            self.ml_binarizer = MultiLabelBinarizer()
            X_encoded = self.ml_binarizer.fit_transform(X)

            # Train Random Forest classifier
            self.ml_model = RandomForestClassifier(n_estimators=100, random_state=42)
            self.ml_model.fit(X_encoded, y)
            
            self.is_trained = True
            return True
            
        except Exception as e:
            print(f"Error training ML model: {e}")
            return False

    def predict_ml_score(self, user_profile, career):
        """Predict ML score for user-career combination"""
        if not self.is_trained or not self.ml_model:
            return 0

        try:
            # Create user features
            user_features = []
            user_features.extend(self.normalize_input(user_profile.likes))
            user_features.extend(self.normalize_input(user_profile.subjects))
            user_features.extend(self.normalize_input(user_profile.skills))

            # Encode user features
            user_encoded = self.ml_binarizer.transform([user_features])

            # Get prediction probabilities
            probabilities = self.ml_model.predict_proba(user_encoded)
            
            # Find the index of the career in the classes
            try:
                career_index = list(self.ml_model.classes_).index(career.name)
                return probabilities[0][career_index] * 100
            except ValueError:
                return 0

        except Exception as e:
            print(f"Error in ML prediction: {e}")
            return 0

    def get_recommendations(self, user_profile, limit=10):
        """Get career recommendations for a user"""
        if not self.is_trained:
            self.train_ml_model()

        careers = Career.objects.all()
        recommendations = []
        
        # Determine user focus: education or career goals
        user_focus = self.determine_user_focus(user_profile)

        for career in careers:
            score = self.calculate_hybrid_score(user_profile, career)
            if score > 0:  # Only include careers with some match
                recommendations.append({
                    'career': career,
                    'score': score,
                    'tag_score': self.calculate_tag_score(user_profile, career),
                    'ml_score': self.predict_ml_score(user_profile, career) if self.is_trained else 0,
                    'user_focus': user_focus  # Add focus information
                })

        # Sort by score (highest first)
        recommendations.sort(key=lambda x: x['score'], reverse=True)

        return recommendations[:limit]
    
    def determine_user_focus(self, user_profile):
        """Determine if user is focused on education or career goals"""
        education_keywords = ['study', 'college', 'university', 'degree', 'education', 'learn', 'course', 'bca', 'btech', 'be', 'engineering']
        job_keywords = ['job', 'career', 'work', 'employment', 'salary', 'profession', 'company', 'business']
        
        career_goals_text = (user_profile.career_goals or '').lower()
        
        # Check education focus
        education_score = sum(1 for keyword in education_keywords if keyword in career_goals_text)
        
        # Check job focus
        job_score = sum(1 for keyword in job_keywords if keyword in career_goals_text)
        
        # If no career goals, default to education focus
        if not career_goals_text.strip():
            return 'education'
        
        # Determine focus based on keyword counts
        if education_score > job_score:
            return 'education'
        elif job_score > education_score:
            return 'job'
        else:
            # If equal or no clear keywords, check education level presence
            if user_profile.education_level:
                return 'education'
            else:
                return 'job'

    def search_careers(self, query, education_level=None, skills_filter=None):
        """Search careers based on query and filters"""
        careers = Career.objects.all()
        
        # Text search
        if query:
            query = query.lower()
            careers = careers.filter(
                models.Q(name__icontains=query) |
                models.Q(description__icontains=query) |
                models.Q(tags__icontains=query) |
                models.Q(subjects__icontains=query) |
                models.Q(skills__icontains=query)
            )

        # Filter by skills
        if skills_filter:
            career_ids = []
            for career in careers:
                career_skills = [skill.lower() for skill in career.skills]
                if any(skill.lower() in career_skills for skill in skills_filter):
                    career_ids.append(career.id)
            careers = Career.objects.filter(id__in=career_ids)

        return careers

    def get_career_roadmap(self, career):
        """Generate career roadmap for a specific career"""
        roadmap = {
            'career': career,
            'required_skills': career.skills,
            'higher_studies': career.higher_studies.all(),
            'related_subjects': career.subjects,
            'steps': []
        }

        # Generate roadmap steps based on education level
        education_steps = {
            'HIGH_SCHOOL': ['Focus on relevant subjects', 'Develop foundational skills'],
            'UNDERGRADUATE': ['Complete bachelor\'s degree', 'Gain internship experience'],
            'GRADUATE': ['Gain work experience', 'Consider specialization'],
            'POSTGRADUATE': ['Pursue advanced studies', 'Build professional network'],
            'PHD': ['Conduct research', 'Publish papers', 'Teach or consult']
        }

        for level, steps in education_steps.items():
            roadmap['steps'].append({
                'level': level,
                'steps': steps
            })

        return roadmap
