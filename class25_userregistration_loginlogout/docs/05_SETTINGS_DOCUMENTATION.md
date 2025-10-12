# Settings Documentation - settings.py

## Overview
This file contains all configuration settings for the Django project. It controls database connections, installed apps, middleware, static files, media uploads, security settings, and email configuration.

**File**: `class25_userregistration_loginlogout/settings.py`

---

## Base Configuration

### BASE_DIR
```python
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
```

**Purpose**: Root directory of the project  
**Type**: `pathlib.Path` object  
**Value**: `/path/to/class25_userregistration_loginlogout/`

**Usage**:
- Reference other directories relative to project root
- Build paths for templates, static files, media, database

**Examples**:
```python
TEMPLATES_DIRS = os.path.join(BASE_DIR, 'templates')
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

---

### TEMPLATES_DIRS
```python
TEMPLATES_DIRS = os.path.join(BASE_DIR, 'templates')
```

**Purpose**: Location of template files  
**Type**: String path  
**Value**: `<BASE_DIR>/templates/`

---

## Security Settings

### SECRET_KEY
```python
SECRET_KEY = 'django-insecure-7=90#3b3!i1s%ir0ww2ycut#an+$3!xn267xdbwg=_4!u02&#n'
```

**Purpose**: Cryptographic signing key for:
- Session cookies
- CSRF tokens
- Password reset tokens
- Cryptographic hashing

**⚠️ SECURITY WARNING**:
- Keep secret in production
- Don't commit to version control
- Use environment variables in production

**Production Best Practice**:
```python
import os
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'fallback-secret-key')
```

---

### DEBUG
```python
DEBUG = True
```

**Purpose**: Enable/disable debug mode  
**Development**: `True` - Shows detailed error pages  
**Production**: `False` - Shows generic error pages

**When DEBUG = True**:
- ✅ Detailed error traceback
- ✅ Shows SQL queries in debug toolbar
- ✅ Serves static files automatically
- ✅ Detailed 404 pages

**When DEBUG = False** (Production):
- ❌ No detailed errors (prevents information leak)
- ✅ Requires ALLOWED_HOSTS configuration
- ❌ Doesn't serve static files (use web server)

**⚠️ SECURITY WARNING**: Never deploy with DEBUG = True

---

### ALLOWED_HOSTS
```python
ALLOWED_HOSTS = []
# ALLOWED_HOSTS = ['192.168.219.131']
```

**Purpose**: List of valid Host headers  
**Development**: Empty list `[]` allows `localhost` and `127.0.0.1`  
**Production**: Must list all valid domain names

**Examples**:
```python
# Development
ALLOWED_HOSTS = []  # Allows localhost only when DEBUG=True

# Production
ALLOWED_HOSTS = ['studyhub.com', 'www.studyhub.com', '192.168.1.100']

# Using environment variable
ALLOWED_HOSTS = os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
```

---

## Application Configuration

### INSTALLED_APPS
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app',
]
```

**Purpose**: List of all Django apps enabled in the project

---

#### Django Built-in Apps

##### 1. django.contrib.admin
- **Purpose**: Admin panel functionality
- **URL**: `/admin/`
- **Features**: Model management, user management, CRUD operations

##### 2. django.contrib.auth
- **Purpose**: Authentication system
- **Provides**: User model, login/logout, permissions, password hashing
- **Models**: User, Group, Permission

##### 3. django.contrib.contenttypes
- **Purpose**: Track all models in the project
- **Use Case**: Generic relations, permissions system

##### 4. django.contrib.sessions
- **Purpose**: Session framework
- **Storage**: Database-backed sessions
- **Usage**: `request.session['key'] = value`

##### 5. django.contrib.messages
- **Purpose**: Flash messages framework
- **Usage**: `messages.success(request, 'Registration successful!')`
- **Types**: success, error, warning, info, debug

##### 6. django.contrib.staticfiles
- **Purpose**: Static files management (CSS, JavaScript, images)
- **Command**: `python manage.py collectstatic`
- **Development**: Automatically serves static files

---

#### Custom Apps

##### app
- **Purpose**: Main application containing models, views, forms
- **Location**: `app/` directory
- **Contains**: Profile_Data model, all views, forms, URLs

---

## Middleware Configuration

### MIDDLEWARE
```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

**Purpose**: Process requests/responses in order  
**Execution**: Top to bottom for requests, bottom to top for responses

---

#### Middleware Components

##### 1. SecurityMiddleware
- **Purpose**: Security enhancements
- **Features**: HTTPS redirect, security headers, SSL redirect

##### 2. SessionMiddleware
- **Purpose**: Enable session support
- **Provides**: `request.session` object
- **Storage**: Database (by default)

##### 3. CommonMiddleware
- **Purpose**: Common features
- **Features**: URL normalization, ETags, append slash to URLs

##### 4. CsrfViewMiddleware
- **Purpose**: CSRF (Cross-Site Request Forgery) protection
- **Requirement**: `{% csrf_token %}` in all POST forms
- **Security**: Prevents unauthorized form submissions

##### 5. AuthenticationMiddleware
- **Purpose**: Associate users with requests
- **Provides**: `request.user` object
- **Requirement**: Must come after SessionMiddleware

##### 6. MessageMiddleware
- **Purpose**: Enable messages framework
- **Provides**: `messages.success()`, `messages.error()`, etc.

##### 7. XFrameOptionsMiddleware
- **Purpose**: Clickjacking protection
- **Feature**: Prevents site from being embedded in frames
- **Header**: Sets `X-Frame-Options: DENY`

---

#### Middleware Flow

**Request Processing** (Top to Bottom):
```
Browser → SecurityMiddleware → SessionMiddleware → CommonMiddleware → 
CsrfViewMiddleware → AuthenticationMiddleware → MessageMiddleware → 
XFrameOptionsMiddleware → View
```

**Response Processing** (Bottom to Top):
```
View → XFrameOptionsMiddleware → MessageMiddleware → 
AuthenticationMiddleware → CsrfViewMiddleware → CommonMiddleware → 
SessionMiddleware → SecurityMiddleware → Browser
```

---

## URL Configuration

### ROOT_URLCONF
```python
ROOT_URLCONF = 'class25_userregistration_loginlogout.urls'
```

**Purpose**: Root URL configuration module  
**Points To**: `class25_userregistration_loginlogout/urls.py`  
**Effect**: Django starts URL routing from this file

---

## Template Configuration

### TEMPLATES
```python
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [TEMPLATES_DIRS],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
```

---

#### Template Settings Explained

##### BACKEND
```python
'BACKEND': 'django.template.backends.django.DjangoTemplates'
```
**Purpose**: Template engine to use  
**Default**: Django's built-in template system  
**Alternative**: Jinja2

##### DIRS
```python
'DIRS': [TEMPLATES_DIRS]
```
**Purpose**: Directories to search for templates  
**Value**: `['<BASE_DIR>/templates/']`  
**Priority**: Checked before app templates

##### APP_DIRS
```python
'APP_DIRS': True
```
**Purpose**: Search for templates in app directories  
**Location**: Looks in `app/templates/` for each installed app  
**Search Order**: DIRS first, then app directories

---

#### Context Processors

Context processors add variables to all template contexts.

##### 1. debug
```python
'django.template.context_processors.debug'
```
**Adds**: `debug` variable (True/False)  
**Usage**: `{% if debug %}...{% endif %}`

##### 2. request
```python
'django.template.context_processors.request'
```
**Adds**: `request` object to templates  
**Usage**: `{{ request.user }}`, `{{ request.path }}`

##### 3. auth
```python
'django.contrib.auth.context_processors.auth'
```
**Adds**: `user`, `perms` variables  
**Usage**: `{{ user.username }}`, `{% if user.is_authenticated %}`

##### 4. messages
```python
'django.contrib.messages.context_processors.messages'
```
**Adds**: `messages` variable  
**Usage**: 
```html
{% for message in messages %}
    {{ message }}
{% endfor %}
```

---

## WSGI Configuration

### WSGI_APPLICATION
```python
WSGI_APPLICATION = 'class25_userregistration_loginlogout.wsgi.application'
```

**Purpose**: WSGI application for deployment  
**File**: `class25_userregistration_loginlogout/wsgi.py`  
**Use**: Production deployment with Apache/Nginx + Gunicorn/uWSGI

---

## Database Configuration

### DATABASES
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

---

#### Database Settings Explained

##### ENGINE
```python
'ENGINE': 'django.db.backends.sqlite3'
```

**Current**: SQLite3 (file-based database)  
**Alternatives**:
```python
# PostgreSQL (Recommended for production)
'ENGINE': 'django.db.backends.postgresql'

# MySQL
'ENGINE': 'django.db.backends.mysql'

# Oracle
'ENGINE': 'django.db.backends.oracle'
```

##### NAME
```python
'NAME': BASE_DIR / 'db.sqlite3'
```

**SQLite**: File path to database  
**Location**: `<project_root>/db.sqlite3`  
**Size**: Grows with data

---

#### PostgreSQL Configuration (Production)

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'studyhub_db',
        'USER': 'studyhub_user',
        'PASSWORD': 'secure_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

---

## Password Validation

### AUTH_PASSWORD_VALIDATORS
```python
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

---

#### Validators Explained

##### 1. UserAttributeSimilarityValidator
- **Purpose**: Password can't be too similar to user attributes
- **Checks**: Similarity to username, first_name, last_name, email
- **Example**: User "john_doe" can't use password "johndoe123"

##### 2. MinimumLengthValidator
- **Purpose**: Enforce minimum password length
- **Default**: 8 characters
- **Customization**:
```python
{
    'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    'OPTIONS': {'min_length': 12}
}
```

##### 3. CommonPasswordValidator
- **Purpose**: Prevent common passwords
- **Database**: Checks against list of 20,000 common passwords
- **Example**: Rejects "password123", "qwerty", "123456"

##### 4. NumericPasswordValidator
- **Purpose**: Password can't be entirely numeric
- **Example**: Rejects "12345678", "98765432"

---

#### Validation in Action

```python
# Valid passwords
"MySecure#Pass123"  ✅
"Django@2024!Study"  ✅

# Invalid passwords
"12345678"           ❌ (entirely numeric)
"password"           ❌ (too common)
"abc123"             ❌ (too short, if min_length=8)
```

---

## Internationalization

### LANGUAGE_CODE
```python
LANGUAGE_CODE = 'en-us'
```
**Purpose**: Default language  
**Format**: `language-country`  
**Examples**: `'en-us'`, `'en-gb'`, `'fr'`, `'es'`

### TIME_ZONE
```python
TIME_ZONE = 'UTC'
```
**Purpose**: Default timezone  
**Current**: UTC (Coordinated Universal Time)  
**Examples**: `'America/New_York'`, `'Asia/Kolkata'`, `'Europe/London'`

**India Timezone**:
```python
TIME_ZONE = 'Asia/Kolkata'
```

### USE_I18N
```python
USE_I18N = True
```
**Purpose**: Enable internationalization (translation) system  
**Effect**: Allows multi-language support

### USE_TZ
```python
USE_TZ = True
```
**Purpose**: Enable timezone-aware datetimes  
**Effect**: Stores datetimes in UTC, converts based on TIME_ZONE  
**Recommended**: Keep `True` for consistency

---

## Static Files Configuration

### STATIC_URL
```python
STATIC_URL = 'static/'
```

**Purpose**: URL prefix for static files  
**Usage**: `<link href="{% static 'css/style.css' %}">`  
**Serves From**: `http://127.0.0.1:8000/static/`

### STATICFILES_DIRS
```python
STATICFILES_DIRS = [
    BASE_DIR / "static"
]
```

**Purpose**: Directories containing static files  
**Development**: Files served from these directories  
**Location**: `<project_root>/static/`

**Structure**:
```
static/
├── css/
│   ├── home.css
│   ├── login.css
│   ├── main.css
│   └── register.css
└── js/
    └── main.js
```

### STATIC_ROOT
```python
STATIC_ROOT = os.path.join(BASE_DIR, '/')
```

**Purpose**: Directory for `collectstatic` command  
**Production**: Web server serves from this directory  
**⚠️ Current Setting**: Should be changed

**Better Configuration**:
```python
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
```

**Command**:
```bash
python manage.py collectstatic
```
Collects all static files into STATIC_ROOT.

---

## Media Files Configuration

### MEDIA_ROOT
```python
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

**Purpose**: Directory for user-uploaded files  
**Location**: `<project_root>/media/`  
**Contents**: Profile pictures, documents, etc.

**Structure**:
```
media/
└── Profile_photo/
    ├── Ajit_Image__1__30kb-removebg-preview_1.png
    ├── Ducati.png
    ├── photo.jpg
    └── sidhant_photo_1.jpeg
```

### MEDIA_URL
```python
MEDIA_URL = 'media/'
```

**Purpose**: URL prefix for media files  
**Access**: `http://127.0.0.1:8000/media/Profile_photo/photo.jpg`  
**Usage**: `{{ profile.Profile_Pic.url }}`

---

#### Media Files in Production

**Development**: Served by Django  
**Production**: Served by web server (Nginx/Apache)

**Nginx Configuration**:
```nginx
location /media/ {
    alias /path/to/project/media/;
}
```

---

## Database Field Configuration

### DEFAULT_AUTO_FIELD
```python
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
```

**Purpose**: Default primary key field type  
**Type**: 64-bit integer (BigInteger)  
**Range**: -9,223,372,036,854,775,808 to 9,223,372,036,854,775,807

**Alternative**:
```python
DEFAULT_AUTO_FIELD = 'django.db.models.AutoField'  # 32-bit integer
```

---

## Email Configuration

### Email Settings
```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_HOST_USER = 'ajitkumarbehera432@gmail.com'
EMAIL_HOST_PASSWORD = 'absq wikz eptw imcb'
EMAIL_USE_TLS = True
EMAIL_USE_SSL = False
EMAIL_PORT = 587
```

---

#### Email Settings Explained

##### EMAIL_HOST
```python
EMAIL_HOST = 'smtp.gmail.com'
```
**Purpose**: SMTP server address  
**Gmail**: `smtp.gmail.com`  
**Other Providers**:
- Outlook: `smtp.office365.com`
- Yahoo: `smtp.mail.yahoo.com`

##### EMAIL_HOST_USER
```python
EMAIL_HOST_USER = 'ajitkumarbehera432@gmail.com'
```
**Purpose**: Email account username  
**⚠️ Security**: Should use environment variable

##### EMAIL_HOST_PASSWORD
```python
EMAIL_HOST_PASSWORD = 'absq wikz eptw imcb'
```
**Purpose**: Email account password  
**Format**: App-specific password (not regular password)  
**⚠️ CRITICAL**: Never commit to version control!

**Secure Configuration**:
```python
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_PASSWORD')
```

##### EMAIL_USE_TLS
```python
EMAIL_USE_TLS = True
```
**Purpose**: Use TLS encryption  
**Port**: Requires port 587  
**Security**: Encrypts email transmission

##### EMAIL_USE_SSL
```python
EMAIL_USE_SSL = False
```
**Purpose**: Use SSL encryption  
**Alternative to TLS**: Use either TLS or SSL, not both  
**SSL Port**: 465

##### EMAIL_PORT
```python
EMAIL_PORT = 587
```
**Purpose**: SMTP port number  
**TLS**: 587  
**SSL**: 465  
**No Encryption**: 25

---

#### Gmail App Password Setup

1. Enable 2-Factor Authentication on Gmail
2. Go to Google Account → Security → App Passwords
3. Generate app-specific password
4. Use generated password in `EMAIL_HOST_PASSWORD`

---

#### Sending Email Example

```python
from django.core.mail import send_mail

send_mail(
    'Welcome to StudyHub',                    # Subject
    'Thank you for registering!',             # Message
    'noreply@studyhub.com',                   # From email
    ['user@example.com'],                     # To email(s)
    fail_silently=False,                      # Raise errors
)
```

---

## Configuration File Structure

```
class25_userregistration_loginlogout/
├── __init__.py
├── settings.py          ← This file
├── urls.py
├── wsgi.py
└── asgi.py
```

---

## Environment-Based Configuration

### Development vs Production

**Current**: All settings in one file  
**Better**: Separate settings for environments

#### Directory Structure
```
class25_userregistration_loginlogout/
├── settings/
│   ├── __init__.py
│   ├── base.py          # Common settings
│   ├── development.py   # DEBUG=True, SQLite
│   └── production.py    # DEBUG=False, PostgreSQL
```

#### base.py (Common Settings)
```python
INSTALLED_APPS = [...]
MIDDLEWARE = [...]
TEMPLATES = [...]
```

#### development.py
```python
from .base import *

DEBUG = True
ALLOWED_HOSTS = []
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

#### production.py
```python
from .base import *

DEBUG = False
ALLOWED_HOSTS = ['studyhub.com']
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        # ... PostgreSQL config
    }
}
```

#### Usage
```bash
# Development
python manage.py runserver --settings=class25_userregistration_loginlogout.settings.development

# Production
python manage.py runserver --settings=class25_userregistration_loginlogout.settings.production
```

---

## Environment Variables

### Using python-decouple

**Install**:
```bash
pip install python-decouple
```

**Create .env file**:
```
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=postgresql://user:pass@localhost/dbname
EMAIL_PASSWORD=your-app-password
```

**In settings.py**:
```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
EMAIL_HOST_PASSWORD = config('EMAIL_PASSWORD')
```

---

## Security Best Practices

### 1. Secret Key
```python
# Bad
SECRET_KEY = 'hardcoded-secret-key'

# Good
SECRET_KEY = os.environ.get('SECRET_KEY')
```

### 2. Debug Mode
```python
# Bad (Production)
DEBUG = True

# Good (Production)
DEBUG = False
```

### 3. Allowed Hosts
```python
# Bad (Production)
ALLOWED_HOSTS = []

# Good (Production)
ALLOWED_HOSTS = ['studyhub.com', 'www.studyhub.com']
```

### 4. Email Password
```python
# Bad
EMAIL_HOST_PASSWORD = 'password123'

# Good
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_PASSWORD')
```

### 5. Database Credentials
```python
# Bad
'PASSWORD': 'mypassword'

# Good
'PASSWORD': os.environ.get('DB_PASSWORD')
```

---

## Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use PostgreSQL/MySQL instead of SQLite
- [ ] Set `SECRET_KEY` from environment variable
- [ ] Use environment variables for sensitive data
- [ ] Configure static files serving (Nginx/Apache)
- [ ] Configure media files serving
- [ ] Enable HTTPS
- [ ] Set up email backend properly
- [ ] Configure logging
- [ ] Set up database backups
- [ ] Use strong passwords
- [ ] Enable security middleware
- [ ] Run `python manage.py check --deploy`

---

## Django Management Commands

### Common Commands
```bash
# Run development server
python manage.py runserver

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run shell
python manage.py shell

# Check for issues
python manage.py check

# Check deployment settings
python manage.py check --deploy
```

---

## Related Files
- **urls.py**: Uses ROOT_URLCONF setting
- **wsgi.py**: Uses WSGI_APPLICATION setting
- **manage.py**: Loads settings module
- **models.py**: Uses DATABASE settings
- **templates/**: Uses TEMPLATES settings
