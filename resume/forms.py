from django import forms
from django.core.exceptions import ValidationError


class ContactForm(forms.Form):
    """Contact form with honeypot anti-spam protection"""
    name = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Your Name',
            'required': True,
        }),
        label='Name'
    )
    
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-input',
            'placeholder': 'your.email@example.com',
            'required': True,
        }),
        label='Email'
    )
    
    subject = forms.CharField(
        max_length=200,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Subject',
            'required': True,
        }),
        label='Subject'
    )
    
    message = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-textarea',
            'placeholder': 'Your message...',
            'rows': 6,
            'required': True,
        }),
        label='Message'
    )
    
    # Honeypot field - hidden from users, bots will fill it
    website = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'honeypot',
            'tabindex': '-1',
            'autocomplete': 'off',
        }),
        label=''
    )
    
    def clean_website(self):
        """Honeypot field - should always be empty for real users"""
        # Don't raise error here - let the view handle spam detection silently
        # This allows the form to validate, and the view will check the value
        return self.cleaned_data.get('website', '')
