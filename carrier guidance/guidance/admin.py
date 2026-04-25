from django.contrib import admin
from django.utils.html import format_html
from .models import Career, HigherStudy, UserProfile, SavedResult


@admin.register(Career)
class CareerAdmin(admin.ModelAdmin):
    list_display = ['name', 'salary_range', 'job_outlook', 'created_at', 'career_tags', 'career_skills']
    list_filter = ['salary_range', 'job_outlook', 'created_at']
    search_fields = ['name', 'description', 'tags', 'subjects', 'skills']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'salary_range', 'job_outlook')
        }),
        ('Classification', {
            'fields': ('tags', 'subjects', 'skills')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def career_tags(self, obj):
        return ', '.join(obj.tags[:3]) + ('...' if len(obj.tags) > 3 else '')
    career_tags.short_description = 'Tags'
    
    def career_skills(self, obj):
        return ', '.join(obj.skills[:3]) + ('...' if len(obj.skills) > 3 else '')
    career_skills.short_description = 'Skills'


@admin.register(HigherStudy)
class HigherStudyAdmin(admin.ModelAdmin):
    list_display = ['course_name', 'career', 'level', 'duration']
    list_filter = ['level', 'duration']
    search_fields = ['course_name', 'career__name', 'description']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('career', 'course_name', 'level', 'duration')
        }),
        ('Details', {
            'fields': ('description', 'prerequisites')
        }),
    )


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'education_level', 'interests_count', 'subjects_count', 'skills_count', 'created_at']
    list_filter = ['education_level', 'created_at']
    search_fields = ['user__username', 'user__email', 'career_goals']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'education_level')
        }),
        ('Preferences', {
            'fields': ('likes', 'subjects', 'skills')
        }),
        ('Goals', {
            'fields': ('career_goals',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def interests_count(self, obj):
        return len(obj.likes) if obj.likes else 0
    interests_count.short_description = 'Interests'
    
    def subjects_count(self, obj):
        return len(obj.subjects) if obj.subjects else 0
    subjects_count.short_description = 'Subjects'
    
    def skills_count(self, obj):
        return len(obj.skills) if obj.skills else 0
    skills_count.short_description = 'Skills'


@admin.register(SavedResult)
class SavedResultAdmin(admin.ModelAdmin):
    list_display = ['user', 'career', 'match_score', 'saved_at']
    list_filter = ['match_score', 'saved_at']
    search_fields = ['user__username', 'career__name']
    readonly_fields = ['saved_at']
    
    fieldsets = (
        ('Saved Result', {
            'fields': ('user', 'career', 'match_score')
        }),
        ('Timestamps', {
            'fields': ('saved_at',),
            'classes': ('collapse',)
        }),
    )
    
    def get_readonly_fields(self, request, obj=None):
        readonly_fields = list(self.readonly_fields)
        if obj:  # editing an existing object
            readonly_fields.extend(['user', 'career', 'match_score'])
        return readonly_fields


# Customize admin site header and title
admin.site.site_header = 'Career Guidance System Administration'
admin.site.site_title = 'Career Guidance Admin'
admin.site.index_title = 'Welcome to Career Guidance System Administration'
