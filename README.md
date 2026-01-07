# Professional Resume Website

A premium cybersecurity-themed resume website built with Django, featuring a modern two-panel layout with dynamic content management through Django admin.

## Features

- **Professional Design**: Cybersecurity-themed color palette with neon green accents
- **Two-Panel Layout**: Left panel with profile image and navigation, right panel with content
- **Dynamic Content**: All content managed through Django admin panel
- **Skills Section**: Animated progress bars for technical skills
- **Projects Section**: Showcase GitHub projects with clickable links
- **Contact Form**: SMTP email contact form with anti-spam protection
- **Smooth Navigation**: Category-based navigation with smooth scrolling
- **Media Management**: Profile images uploaded and served via Django media files
- **Responsive Design**: Works on desktop and mobile devices

## Tech Stack

- **Backend**: Python Django 5.2+
- **Frontend**: HTML5, CSS3 (custom cybersecurity theme)
- **Database**: SQLite (default, easily switchable)
- **Image Handling**: Pillow for image processing
- **Environment Variables**: python-dotenv for secure configuration
- **Email**: Gmail SMTP with App Password authentication

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Configure Email Settings (Required for Contact Form)

A `.env` file has been created in the project root with your email configuration. You need to:

1. **Enable 2-Factor Authentication (2FA) on your Gmail account**:
   - This is **required** to generate App Passwords
   - Go to https://myaccount.google.com/security
   - Enable 2-Step Verification if not already enabled

2. **Generate a Gmail App Password**:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" as the app
   - Select "Other (Custom name)" as the device
   - Enter "Django Resume Site" as the name
   - Click "Generate"
   - **Copy the 16-character password** (it will look like: `abcd efgh ijkl mnop`)

3. **Update the `.env` file**:
   - Open `.env` in the project root
   - Replace `YOUR_GMAIL_APP_PASSWORD_HERE` with your actual Gmail App Password
   - **Important**: Remove any spaces from the password (e.g., `abcdefghijklmnop`)
   - Save the file

The `.env` file is already configured with:
- `EMAIL_HOST=smtp.gmail.com`
- `EMAIL_PORT=587`
- `EMAIL_USE_TLS=True`
- `EMAIL_HOST_USER=berserkguts896@gmail.com`
- `DEFAULT_FROM_EMAIL=berserkguts896@gmail.com`
- `CONTACT_RECEIVER_EMAIL=azamchikeshmurodov@gmail.com`

**Important Notes**:
- The `.env` file is in `.gitignore` and will not be committed to version control
- **You CANNOT use your regular Gmail password** - you MUST use an App Password
- App Passwords are only available if 2FA is enabled on your Google account
- If email sending fails, check the console output for detailed error messages

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

### 5. Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000` to see your resume website.

### 6. Access Admin Panel

Visit `http://127.0.0.1:8000/admin` and log in with your superuser credentials.

## Admin Panel Setup

### Add Profile Information

1. Go to **Resume > Profiles** in the admin panel
2. Click **Add Profile**
3. Fill in:
   - Name
   - Title (e.g., "Python Django Developer & Cybersecurity Engineer")
   - Upload a profile image (will be displayed in the left panel)
   - Headline (resume headline)
   - Summary (professional summary)
   - Email, LinkedIn, GitHub (optional social links)

### Add Skills

1. Go to **Resume > Skills**
2. Add skills with:
   - Name (e.g., "Python & Django")
   - Proficiency (0-100)
   - Category (Python & Django, Cybersecurity, Linux & Networking, Web Security)
   - Order (display order)

### Add Projects

1. Go to **Resume > Projects**
2. Add projects with:
   - Title
   - GitHub URL
   - Description
   - Order (display order)
   - Is Active (checkbox to show/hide)

**Note**: If no projects are added, the site will display the default three GitHub projects (Online Study, Pro Shop Project, Big Study Project).

## Contact Form

The website includes a "Get In Touch" contact form that:

- Validates all input fields using Django Forms
- Sends emails via SMTP (configured through environment variables)
- Includes honeypot anti-spam protection
- Displays success/error messages using Django's messages framework
- Matches the cybersecurity theme with dark styling and neon green accents

To use the contact form, ensure your email settings are configured in environment variables (see Setup Instructions above).

## Navigation

The left sidebar includes a navigation menu with smooth scrolling to sections:

- **Home**: Main content with headline and summary
- **Skills**: Skills section with progress bars
- **Projects**: GitHub projects showcase
- **Contact**: Contact form section

The active section is automatically highlighted as you scroll through the page.

## Color Palette

- **Background**: Deep Black (#0B0B0B)
- **Panels**: Dark Charcoal (#121212 - #1A1A1A)
- **Accent**: Neon Cyber Green (#1ED760 / #00FF9C)
- **Text Primary**: White
- **Text Secondary**: Light Gray

## Project Structure

```
my-resume/
├── manage.py
├── requirements.txt
├── resume_site/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── ...
├── resume/               # Main app
│   ├── models.py         # Profile, Skill, Project models
│   ├── forms.py          # ContactForm with validation
│   ├── admin.py          # Admin configuration
│   ├── views.py          # View functions
│   ├── urls.py           # URL routing
│   ├── templates/          # HTML templates
│   │   └── resume/
│   │       ├── base.html
│   │       └── home.html
│   └── static/           # CSS, JS, images
│       └── resume/
│           └── css/
│               └── style.css
├── media/                # User uploaded files (created automatically)
└── db.sqlite3            # Database (created after migrations)
```

## Development Notes

- Profile images are stored in `media/profile/`
- Static files are collected to `staticfiles/` in production
- The site uses Django's development server for media files in DEBUG mode
- All content is dynamically loaded from the database

## License

This project is for personal/professional use.
