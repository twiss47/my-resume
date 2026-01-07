from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from django.core.mail import send_mail
import logging
import traceback
from .models import Profile, Skill, Project
from .forms import ContactForm

from django.conf import settings
from django.contrib import messages
from django.shortcuts import redirect
from django.core.mail import send_mail
import traceback

from .forms import ContactForm


logger = logging.getLogger(__name__)


def home(request):
    """Home page view"""
    try:
        profile = Profile.objects.first()
    except Profile.DoesNotExist:
        profile = None
    
    skills = Skill.objects.all()
    projects = Project.objects.filter(is_active=True)
    
    # Always provide contact form in context
    contact_form = ContactForm()
    
    context = {
        'profile': profile,
        'skills': skills,
        'projects': projects,
        'contact_form': contact_form,
    }
    
    return render(request, 'resume/home.html', context)



def contact(request):
    if request.method != "POST":
        return redirect("/#contact")

    form = ContactForm(request.POST)

    if not form.is_valid():
        # Form errorlarni ko'rsatish
        for field, errors in form.errors.items():
            for err in errors:
                messages.error(request, f"{field}: {err}")
        return redirect("/#contact")

    # Honeypot
    if form.cleaned_data.get("website"):
        messages.success(request, "Message sent successfully!")
        return redirect("/#contact")

    name = form.cleaned_data["name"]
    email = form.cleaned_data["email"]
    subject = form.cleaned_data["subject"]
    message = form.cleaned_data["message"]

    email_subject = f"Contact Form: {subject}"
    email_message = (
        f"New message from resume site:\n\n"
        f"From: {name} <{email}>\n"
        f"Subject: {subject}\n\n"
        f"{message}\n"
    )

    try:
        send_mail(
            email_subject,
            email_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_RECEIVER_EMAIL],
            fail_silently=False,
        )
        messages.success(request, "Message sent successfully!")
    except Exception as e:
        print("CONTACT EMAIL ERROR:", e)
        traceback.print_exc()
        messages.error(request, "Failed to send message. Please try again.")

    return redirect("/#contact")
