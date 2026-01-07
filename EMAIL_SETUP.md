# Email Configuration Guide

This guide explains how to configure SMTP email settings for the contact form.

## Environment Variables

Set the following environment variables in your `.env` file or system environment:

```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=your-email@gmail.com
CONTACT_RECEIVER_EMAIL=your-email@gmail.com
```

## Gmail Setup

1. **Enable 2-Factor Authentication** on your Google account
2. **Generate an App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" and "Other (Custom name)"
   - Enter "Django Resume Site" as the name
   - Copy the generated 16-character password
3. **Use the App Password** as `EMAIL_HOST_PASSWORD` (not your regular Gmail password)

## Other Email Providers

### Outlook/Hotmail
```bash
EMAIL_HOST=smtp-mail.outlook.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
```

### Yahoo
```bash
EMAIL_HOST=smtp.mail.yahoo.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
```

### Custom SMTP Server
```bash
EMAIL_HOST=your-smtp-server.com
EMAIL_PORT=587  # or 465 for SSL
EMAIL_USE_TLS=True  # or False if using SSL
```

## Testing

To test the email configuration:

1. Set all environment variables
2. Start the Django server: `python manage.py runserver`
3. Navigate to the contact form on your site
4. Fill out and submit the form
5. Check the email inbox specified in `CONTACT_RECEIVER_EMAIL`

## Troubleshooting

**Error: "Authentication failed"**
- Verify your email and password are correct
- For Gmail, ensure you're using an App Password, not your regular password
- Check that 2FA is enabled (required for App Passwords)

**Error: "Connection refused"**
- Verify `EMAIL_HOST` and `EMAIL_PORT` are correct
- Check your firewall/network settings
- Some networks block SMTP ports

**Error: "TLS/SSL required"**
- Set `EMAIL_USE_TLS=True` for port 587
- For port 465, you may need to use `EMAIL_USE_SSL=True` instead (modify settings.py)

## Development Without Email

If you don't want to configure email during development, the contact form will still work but will show an error message when attempting to send. You can:

1. Use Django's console email backend for testing:
   ```python
   EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
   ```
   This will print emails to the console instead of sending them.

2. Use a service like Mailtrap for development: https://mailtrap.io/
