"""
Management command to create default profile, skills, and projects data.
Run with: python manage.py create_default_data
"""
from django.core.management.base import BaseCommand
from resume.models import Profile, Skill, Project


class Command(BaseCommand):
    help = 'Creates default profile, skills, and projects data'

    def handle(self, *args, **options):
        # Create default profile if none exists
        if not Profile.objects.exists():
            profile = Profile.objects.create(
                name="Your Name",
                title="Python Django Developer & Cybersecurity Engineer",
                headline="Python Django Developer & Cybersecurity-Oriented Engineer",
                summary="Professional developer specializing in Django web development and cybersecurity practices. Experienced in building secure, scalable web applications with a focus on best security practices.",
                email="your.email@example.com",
                github="https://github.com/twiss47",
            )
            self.stdout.write(self.style.SUCCESS('Created default profile'))
        else:
            self.stdout.write(self.style.WARNING('Profile already exists'))

        # Create default skills if none exist
        if not Skill.objects.exists():
            skills_data = [
                {'name': 'Python & Django', 'proficiency': 90, 'category': 'python', 'order': 1},
                {'name': 'Cybersecurity Fundamentals', 'proficiency': 85, 'category': 'cybersecurity', 'order': 2},
                {'name': 'Linux & Networking', 'proficiency': 80, 'category': 'linux', 'order': 3},
                {'name': 'Web Security', 'proficiency': 75, 'category': 'web_security', 'order': 4},
            ]
            for skill_data in skills_data:
                Skill.objects.create(**skill_data)
            self.stdout.write(self.style.SUCCESS('Created default skills'))
        else:
            self.stdout.write(self.style.WARNING('Skills already exist'))

        # Create default projects if none exist
        if not Project.objects.exists():
            projects_data = [
                {
                    'title': 'Online Study',
                    'github_url': 'https://github.com/twiss47/online-study',
                    'description': 'Django-based online education platform',
                    'order': 1,
                },
                {
                    'title': 'Pro Shop Project',
                    'github_url': 'https://github.com/twiss47/pro-shop-project',
                    'description': 'Django e-commerce style project',
                    'order': 2,
                },
                {
                    'title': 'Big Study Project',
                    'github_url': 'https://github.com/twiss47/big-study-project',
                    'description': 'Large Django learning and experimentation project',
                    'order': 3,
                },
            ]
            for project_data in projects_data:
                Project.objects.create(**project_data)
            self.stdout.write(self.style.SUCCESS('Created default projects'))
        else:
            self.stdout.write(self.style.WARNING('Projects already exist'))

        self.stdout.write(self.style.SUCCESS('\nDefault data setup complete!'))
        self.stdout.write(self.style.SUCCESS('Visit /admin to customize your profile, skills, and projects.'))
