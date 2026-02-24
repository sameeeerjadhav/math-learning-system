# ⚙️ Configuration Guide

This guide explains all the configuration options and where to make changes in the Online Math Learning System.

## 📋 Table of Contents

1. [Database Configuration](#database-configuration)
2. [Email Configuration](#email-configuration)
3. [Security Settings](#security-settings)
4. [Static Files Configuration](#static-files-configuration)
5. [Session Configuration](#session-configuration)
6. [Customization Options](#customization-options)

---

## 🗄️ Database Configuration

### Location
**File**: `config/settings.py`  
**Lines**: ~80-95

### Configuration Options

```python
DATABASES = {
    'default': {
        'ENGINE': 'config.mysql_backend',
        'NAME': 'math_learning_db',      # Database name
        'USER': 'root',                   # MySQL username
        'PASSWORD': '',                   # MySQL password
        'HOST': 'localhost',              # Database host
        'PORT': '3306',                   # MySQL port
        'OPTIONS': {
            'charset': 'utf8mb4',
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
```

### What to Change

| Setting | When to Change | Example Values |
|---------|----------------|----------------|
| `NAME` | Always (use your database name) | `math_learning_db`, `my_quiz_db` |
| `USER` | If not using root | `root`, `admin`, `mathuser` |
| `PASSWORD` | If MySQL has password | `''` (empty), `mypassword123` |
| `HOST` | If database is remote | `localhost`, `127.0.0.1`, `db.example.com` |
| `PORT` | If using non-standard port | `3306`, `3307`, `3308` |

### Common Configurations

#### XAMPP (Default Port)
```python
'NAME': 'math_learning_db',
'USER': 'root',
'PASSWORD': '',
'HOST': 'localhost',
'PORT': '3306',
```

#### XAMPP (Alternative Port)
```python
'NAME': 'math_learning_db',
'USER': 'root',
'PASSWORD': '',
'HOST': 'localhost',
'PORT': '3307',
```

#### Production MySQL
```python
'NAME': 'math_learning_db',
'USER': 'mathuser',
'PASSWORD': 'secure_password_here',
'HOST': '127.0.0.1',
'PORT': '3306',
```

#### Remote Database
```python
'NAME': 'math_learning_db',
'USER': 'remote_user',
'PASSWORD': 'remote_password',
'HOST': 'db.yourserver.com',
'PORT': '3306',
```

---

## 📧 Email Configuration

### Location
**File**: `config/settings.py`  
**Lines**: ~120-130

### Default Configuration (Console Backend)

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

This prints emails to the console (for development).

### Gmail Configuration (Production)

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'Math Learning System <your-email@gmail.com>'
```

**Note**: For Gmail, you need to:
1. Enable 2-factor authentication
2. Generate an "App Password"
3. Use the app password (not your regular password)

### Other Email Providers

#### SendGrid
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.sendgrid.net'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'apikey'
EMAIL_HOST_PASSWORD = 'your-sendgrid-api-key'
```

#### Mailgun
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.mailgun.org'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'postmaster@your-domain.mailgun.org'
EMAIL_HOST_PASSWORD = 'your-mailgun-password'
```

---

## 🔒 Security Settings

### Location
**File**: `config/settings.py`

### Debug Mode

```python
DEBUG = True  # Development
DEBUG = False # Production
```

**⚠️ IMPORTANT**: Always set `DEBUG = False` in production!

### Secret Key

```python
SECRET_KEY = 'django-insecure-...'
```

**⚠️ IMPORTANT**: Change this in production!

Generate a new secret key:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### Allowed Hosts

```python
# Development
ALLOWED_HOSTS = ['localhost', '127.0.0.1']

# Production
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com', '123.45.67.89']
```

### CSRF Settings

```python
CSRF_TRUSTED_ORIGINS = [
    'http://localhost:8000',
    'http://127.0.0.1:8000',
    'https://yourdomain.com',
]
```

---

## 📁 Static Files Configuration

### Location
**File**: `config/settings.py`  
**Lines**: ~140-150

### Default Configuration

```python
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

### Production Configuration

```python
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]
```

Then run:
```bash
python manage.py collectstatic
```

---

## 🕐 Session Configuration

### Location
**File**: `config/settings.py`

### Session Settings

```python
# Session expires when browser closes
SESSION_EXPIRE_AT_BROWSER_CLOSE = True

# Session timeout (in seconds)
SESSION_COOKIE_AGE = 7200  # 2 hours

# Session cookie name
SESSION_COOKIE_NAME = 'math_learning_session'

# Session security (HTTPS only)
SESSION_COOKIE_SECURE = False  # Set to True in production with HTTPS
```

---

## 🎨 Customization Options

### 1. Change Site Name

**File**: `templates/base.html`

```html
<title>{% block title %}Your Site Name{% endblock %}</title>
```

**File**: `templates/authentication/home.html`

```html
<h1 class="hero-title">Your Custom Title</h1>
```

### 2. Change Color Scheme

**File**: `static/css/styles.css`  
**Lines**: ~10-30

```css
:root {
    /* Change these colors */
    --primary-gradient: linear-gradient(135deg, #0ea5e9 0%, #06b6d4 100%);
    --primary-color: #0ea5e9;
    --secondary-color: #06b6d4;
}
```

### 3. Change Footer Text

**File**: `templates/base.html`

```html
<footer class="footer">
    <div class="container">
        <p>&copy; 2026 Your Organization Name. Your tagline here.</p>
    </div>
</footer>
```

### 4. Change Quiz Timer Duration

**File**: `quiz/views.py`

```python
# Find this line (around line 100)
quiz_duration = 2 * 60 * 60  # 2 hours in seconds

# Change to your desired duration
quiz_duration = 1 * 60 * 60  # 1 hour
quiz_duration = 30 * 60      # 30 minutes
```

### 5. Change Class Levels

**File**: `authentication/forms.py`

```python
class_level = forms.ChoiceField(
    choices=[
        ('5', 'Class 5'),
        ('6', 'Class 6'),
        # Add or remove classes here
        ('12', 'Class 12'),  # Example: Add Class 12
    ]
)
```

### 6. Add More Subjects

**File**: `quiz/models.py`

```python
SUBJECT_CHOICES = [
    ('algebra', 'Algebra'),
    ('geometry', 'Geometry'),
    ('trigonometry', 'Trigonometry'),
    ('probability', 'Probability'),
    ('physics', 'Physics'),  # Add new subject
]
```

---

## 🌐 Production Deployment Settings

### Checklist

```python
# config/settings.py

# 1. Debug Mode
DEBUG = False

# 2. Secret Key
SECRET_KEY = 'your-new-secret-key-here'

# 3. Allowed Hosts
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# 4. Database (use production credentials)
DATABASES = {
    'default': {
        'ENGINE': 'config.mysql_backend',
        'NAME': 'production_db',
        'USER': 'production_user',
        'PASSWORD': 'strong_password',
        'HOST': 'db.server.com',
        'PORT': '3306',
    }
}

# 5. Static Files
STATIC_ROOT = BASE_DIR / 'staticfiles'

# 6. Security Settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# 7. Email (use real SMTP)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

---

## 🔧 Environment Variables (Recommended)

For better security, use environment variables:

### 1. Install python-decouple

```bash
pip install python-decouple
```

### 2. Create .env file

```env
SECRET_KEY=your-secret-key-here
DEBUG=False
DB_NAME=math_learning_db
DB_USER=root
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=3306
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### 3. Update settings.py

```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)

DATABASES = {
    'default': {
        'ENGINE': 'config.mysql_backend',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
    }
}
```

---

## 📝 Quick Reference

### Files to Edit

| What to Change | File Location | Line Numbers |
|----------------|---------------|--------------|
| Database credentials | `config/settings.py` | 80-95 |
| Email settings | `config/settings.py` | 120-130 |
| Debug mode | `config/settings.py` | 25 |
| Allowed hosts | `config/settings.py` | 28 |
| Site name | `templates/base.html` | 6 |
| Color scheme | `static/css/styles.css` | 10-30 |
| Quiz duration | `quiz/views.py` | ~100 |
| Class levels | `authentication/forms.py` | ~30 |

---

## ❓ Common Questions

### Q: How do I change the database name?
**A**: Edit `config/settings.py`, line ~82, change `'NAME': 'math_learning_db'` to your database name.

### Q: How do I use a different MySQL port?
**A**: Edit `config/settings.py`, line ~87, change `'PORT': '3306'` to your port number.

### Q: How do I add a password to MySQL?
**A**: Edit `config/settings.py`, line ~84, change `'PASSWORD': ''` to `'PASSWORD': 'your_password'`.

### Q: How do I change the quiz time limit?
**A**: Edit `quiz/views.py`, find `quiz_duration = 2 * 60 * 60` and change the value.

### Q: How do I change the website colors?
**A**: Edit `static/css/styles.css`, modify the `:root` CSS variables at the top.

---

## 🆘 Need Help?

If you need help with configuration:
1. Check this guide first
2. See [INSTALLATION.md](INSTALLATION.md) for setup help
3. Open an issue on GitHub with your question

---

**Happy Configuring! 🎉**
