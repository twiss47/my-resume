from django.contrib import admin
from .models import Profile, Skill, Project


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'title', 'profile_image')
        }),
        ('Content', {
            'fields': ('headline', 'summary')
        }),
        ('Social Links', {
            'fields': ('email', 'linkedin', 'github'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'proficiency', 'order']
    list_filter = ['category']
    list_editable = ['proficiency', 'order']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'github_url', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
