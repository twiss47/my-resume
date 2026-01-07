from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Profile(models.Model):
    """Main profile information for the resume"""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=200, help_text="Professional title/role")
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    headline = models.CharField(max_length=300, help_text="Resume headline")
    summary = models.TextField(help_text="Professional summary")
    email = models.EmailField(blank=True, null=True)
    linkedin = models.URLField(blank=True, null=True)
    github = models.URLField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profiles"
    
    def __str__(self):
        return self.name


class Skill(models.Model):
    """Skills with proficiency levels"""
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Proficiency level (0-100)"
    )
    category = models.CharField(
        max_length=50,
        choices=[
            ('python', 'Python & Django'),
            ('cybersecurity', 'Cybersecurity'),
            ('linux', 'Linux & Networking'),
            ('web_security', 'Web Security'),
        ],
        default='python'
    )
    order = models.IntegerField(default=0, help_text="Display order")
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Skill"
        verbose_name_plural = "Skills"
    
    def __str__(self):
        return f"{self.name} ({self.proficiency}%)"


class Project(models.Model):
    """GitHub projects to showcase"""
    title = models.CharField(max_length=200)
    github_url = models.URLField()
    description = models.TextField()
    order = models.IntegerField(default=0, help_text="Display order")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'title']
        verbose_name = "Project"
        verbose_name_plural = "Projects"
    
    def __str__(self):
        return self.title
