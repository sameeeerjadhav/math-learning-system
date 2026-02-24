# 📦 Installation Guide - Online Math Learning System

This guide will walk you through setting up the Online Math Learning System on your local machine step by step.

## 📋 Table of Contents

1. [Prerequisites](#prerequisites)
2. [Step 1: Install Python](#step-1-install-python)
3. [Step 2: Install MySQL](#step-2-install-mysql)
4. [Step 3: Clone the Repository](#step-3-clone-the-repository)
5. [Step 4: Create Virtual Environment](#step-4-create-virtual-environment)
6. [Step 5: Install Dependencies](#step-5-install-dependencies)
7. [Step 6: Configure Database](#step-6-configure-database)
8. [Step 7: Run Migrations](#step-7-run-migrations)
9. [Step 8: Create Admin User](#step-8-create-admin-user)
10. [Step 9: Start the Server](#step-9-start-the-server)
11. [Step 10: Access the Application](#step-10-access-the-application)
12. [Troubleshooting](#troubleshooting)

---

## Prerequisites

Before starting, make sure you have:
- A computer running Windows, macOS, or Linux
- Internet connection for downloading dependencies
- Administrator/sudo access for installations
- Basic command line knowledge

---

## Step 1: Install Python

### Windows:
1. Download Python 3.10+ from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ **IMPORTANT**: Check "Add Python to PATH" during installation
4. Click "Install Now"
5. Verify installation:
   ```bash
   python --version
   ```

### macOS:
```bash
# Using Homebrew
brew install python@3.10
```

### Linux (Ubuntu/Debian):
```bash
sudo apt update
sudo apt install python3.10 python3-pip python3-venv
```

---

## Step 2: Install MySQL

### Option A: Using XAMPP (Recommended for Windows)

1. **Download XAMPP**
   - Visit [apachefriends.org](https://www.apachefriends.org/)
   - Download XAMPP for your OS

2. **Install XAMPP**
   - Run the installer
   - Select "MySQL" component
   - Complete installation

3. **Start MySQL**
   - Open XAMPP Control Panel
   - Click "Start" next to MySQL
   - MySQL will run on port **3306** (or 3307 if 3306 is busy)

4. **Create Database**
   - Click "Admin" next to MySQL (opens phpMyAdmin)
   - Click "New" to create a database
   - Database name: `math_learning_db`
   - Collation: `utf8mb4_general_ci`
   - Click "Create"

### Option B: Standalone MySQL Installation

1. Download MySQL 8.0+ from [mysql.com](https://dev.mysql.com/downloads/)
2. Install with default settings
3. Remember the root password you set
4. Create database:
   ```sql
   CREATE DATABASE math_learning_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
   ```

---

## Step 3: Clone the Repository

```bash
# Navigate to where you want to store the project
cd Desktop  # or any folder you prefer

# Clone the repository
git clone https://github.com/sameeeerjadhav/math-learning-system.git

# Navigate into the project folder
cd math-learning-system
```

---

## Step 4: Create Virtual Environment

A virtual environment keeps your project dependencies isolated.

### Windows:
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate
```

### macOS/Linux:
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate
```

You should see `(venv)` at the beginning of your command prompt.

---

## Step 5: Install Dependencies

With the virtual environment activated:

```bash
pip install -r requirements.txt
```

This will install:
- Django 5.2
- mysqlclient (MySQL connector)
- Other required packages

**Note**: If `mysqlclient` installation fails on Windows, you may need to:
1. Download the wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient)
2. Install it: `pip install mysqlclient-xxx.whl`

---

## Step 6: Configure Database

### 🔧 Edit Database Settings

1. **Open the settings file**:
   ```
   config/settings.py
   ```

2. **Find the DATABASES section** (around line 80):

   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'config.mysql_backend',
           'NAME': 'math_learning_db',      # ← Your database name
           'USER': 'root',                   # ← Your MySQL username
           'PASSWORD': '',                   # ← Your MySQL password
           'HOST': 'localhost',              # ← Usually 'localhost'
           'PORT': '3306',                   # ← Your MySQL port (3306 or 3307)
           'OPTIONS': {
               'charset': 'utf8mb4',
               'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
           },
       }
   }
   ```

3. **Update these values**:

   | Setting | Description | Common Values |
   |---------|-------------|---------------|
   | `NAME` | Database name | `math_learning_db` |
   | `USER` | MySQL username | `root` |
   | `PASSWORD` | MySQL password | Leave empty `''` for XAMPP, or your password |
   | `HOST` | MySQL host | `localhost` or `127.0.0.1` |
   | `PORT` | MySQL port | `3306` (default) or `3307` (XAMPP alternative) |

4. **Example configurations**:

   **XAMPP (Windows) - Port 3306:**
   ```python
   'NAME': 'math_learning_db',
   'USER': 'root',
   'PASSWORD': '',
   'HOST': 'localhost',
   'PORT': '3306',
   ```

   **XAMPP (Windows) - Port 3307:**
   ```python
   'NAME': 'math_learning_db',
   'USER': 'root',
   'PASSWORD': '',
   'HOST': 'localhost',
   'PORT': '3307',
   ```

   **Standalone MySQL with password:**
   ```python
   'NAME': 'math_learning_db',
   'USER': 'root',
   'PASSWORD': 'your_password_here',
   'HOST': 'localhost',
   'PORT': '3306',
   ```

5. **Save the file** (Ctrl+S or Cmd+S)

### 🔍 How to Find Your MySQL Port

**XAMPP Users:**
1. Open XAMPP Control Panel
2. Click "Config" next to MySQL
3. Select "my.ini"
4. Look for `port=` under `[mysqld]` section

**Standalone MySQL:**
```bash
mysql -u root -p
SHOW VARIABLES LIKE 'port';
```

---

## Step 7: Run Migrations

Migrations create the database tables.

```bash
python manage.py migrate
```

You should see output like:
```
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying authentication.0001_initial... OK
  Applying quiz.0001_initial... OK
  ...
```

---

## Step 8: Create Admin User

Run the admin setup script:

```bash
python setup_admin.py
```

This creates:
- **Admin account**: `admin@mathlearning.com` / `admin123`

**⚠️ IMPORTANT**: Change this password after first login!

---

## Step 9: Start the Server

```bash
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

**Keep this terminal window open** while using the application.

---

## Step 10: Access the Application

Open your web browser and visit:

### 🏠 Home Page (Landing Page)
```
http://localhost:8000/
```

### 🔐 Login Page
```
http://localhost:8000/login/
```

### 📝 Register Page
```
http://localhost:8000/register/
```

### 👨‍💼 Admin Login
Use the credentials:
- Email: `admin@mathlearning.com`
- Password: `admin123`

---

## 🎯 Next Steps

### For Administrators:

1. **Login as Admin**
   - Go to `http://localhost:8000/login/`
   - Use admin credentials

2. **Create Chapters**
   - Navigate to Admin Panel
   - Click "Chapter Management"
   - Create chapters for different classes (5-10)

3. **Add Questions**
   - Click "Question Management"
   - Add multiple-choice questions for each chapter
   - Set the correct answer

### For Students:

1. **Register**
   - Go to `http://localhost:8000/register/`
   - Fill in name, email, class level, password
   - Submit

2. **Take Quizzes**
   - Login with your credentials
   - Select your class
   - Choose a chapter
   - Start the quiz

3. **View Progress**
   - Check your dashboard for analytics
   - View leaderboard rankings

---

## 🛠️ Troubleshooting

### Problem: "No module named 'mysqlclient'"

**Solution**:
```bash
pip install mysqlclient
```

If that fails on Windows:
1. Download wheel from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#mysqlclient)
2. Install: `pip install mysqlclient-xxx.whl`

---

### Problem: "Access denied for user 'root'@'localhost'"

**Solution**:
1. Check your MySQL password in `config/settings.py`
2. Verify MySQL is running (XAMPP Control Panel)
3. Test connection:
   ```bash
   mysql -u root -p
   ```

---

### Problem: "Can't connect to MySQL server on 'localhost'"

**Solution**:
1. Make sure MySQL is running (XAMPP or MySQL service)
2. Check the port number in `config/settings.py`
3. Try changing `HOST` from `localhost` to `127.0.0.1`

---

### Problem: "Port 8000 is already in use"

**Solution**:
Run on a different port:
```bash
python manage.py runserver 8080
```
Then visit `http://localhost:8080/`

---

### Problem: "Static files not loading (no CSS/icons)"

**Solution**:
```bash
python manage.py collectstatic
```

---

### Problem: Database tables not created

**Solution**:
```bash
# Delete existing migrations (if any)
python manage.py migrate --fake

# Run migrations again
python manage.py migrate
```

---

## 📊 Optional: Add Sample Data

### Create Sample Chapters:
```bash
python create_chapters.py
```

This creates sample chapters for testing.

### Clean Database:
```bash
python cleanup_chapters.py
```

This removes all chapters and questions (use with caution!).

---

## 🔄 Updating the Application

When you pull new changes from Git:

```bash
# Pull latest changes
git pull origin main

# Install any new dependencies
pip install -r requirements.txt

# Run new migrations
python manage.py migrate

# Restart the server
python manage.py runserver
```

---

## 🚀 Production Deployment

For production deployment, you'll need to:

1. Set `DEBUG = False` in `config/settings.py`
2. Configure `ALLOWED_HOSTS`
3. Use a production database
4. Set up a web server (Nginx/Apache)
5. Use WSGI server (Gunicorn/uWSGI)
6. Configure HTTPS/SSL
7. Set up static file serving

See Django's [deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).

---

## 📞 Need Help?

If you're still having issues:

1. Check the error message carefully
2. Search for the error on Google/Stack Overflow
3. Open an issue on GitHub with:
   - Your operating system
   - Python version (`python --version`)
   - MySQL version
   - Full error message
   - Steps you've tried

---

## ✅ Installation Checklist

- [ ] Python 3.10+ installed
- [ ] MySQL 8.0+ installed and running
- [ ] Repository cloned
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database created (`math_learning_db`)
- [ ] `config/settings.py` updated with database credentials
- [ ] Migrations run (`python manage.py migrate`)
- [ ] Admin user created (`python setup_admin.py`)
- [ ] Server started (`python manage.py runserver`)
- [ ] Application accessible at `http://localhost:8000/`

---

**Congratulations! 🎉 Your Math Learning System is now up and running!**

Visit `http://localhost:8000/` to see your beautiful landing page and start learning!
