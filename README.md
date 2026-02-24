# 📚 Online Math Learning System

A modern, interactive web-based platform for students (Class 5-10) to practice mathematics through quizzes, track their progress, and compete on leaderboards.

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Django](https://img.shields.io/badge/Django-5.2-green.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ Features

### For Students
- 🎯 **Interactive Quizzes** - Multiple-choice questions with instant feedback
- ⏱️ **Timed Challenges** - 2-hour countdown timer for each quiz
- 📊 **Performance Analytics** - Track scores, time taken, and progress over time
- 🏆 **Leaderboards** - Compete with peers and climb the rankings
- 📖 **Concept Reviews** - Access chapter concepts before taking quizzes
- 📱 **Mobile Responsive** - Works perfectly on all devices

### For Administrators
- 📚 **Chapter Management** - Create and organize chapters by class (5-10)
- ❓ **Question Bank** - Add, edit, and delete quiz questions
- 📈 **Analytics Dashboard** - View system-wide statistics and student performance
- 👥 **Student Monitoring** - Track individual student progress and scores
- 📊 **Visual Reports** - Charts and graphs for data visualization

## 🎨 Design Highlights

- Modern blue-to-teal gradient color scheme
- Glassmorphism effects and smooth animations
- Feather Icons for a clean, professional look
- Fully responsive design for mobile, tablet, and desktop
- Attractive landing page with feature showcase

## 🛠️ Technology Stack

- **Backend**: Django 5.2 (Python)
- **Database**: MySQL 8.0
- **Frontend**: HTML5, CSS3, JavaScript
- **Icons**: Feather Icons
- **Charts**: Chart.js
- **Styling**: Custom CSS with modern gradients and animations

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.10 or higher
- MySQL 8.0 or higher (XAMPP recommended for Windows)
- pip (Python package manager)
- Git (for cloning the repository)

## 🚀 Quick Start

See [INSTALLATION.md](INSTALLATION.md) for detailed setup instructions.

```bash
# Clone the repository
git clone https://github.com/sameeeerjadhav/math-learning-system.git
cd math-learning-system

# Install dependencies
pip install -r requirements.txt

# Configure database (see INSTALLATION.md)
# Edit config/settings.py with your database credentials

# Run migrations
python manage.py migrate

# Create admin user
python setup_admin.py

# Start the server
python manage.py runserver
```

Visit `http://localhost:8000` to see the landing page!

## 📁 Project Structure

```
math-learning-system/
├── admin_panel/          # Admin dashboard and management
├── analytics/            # Performance analytics and charts
├── authentication/       # User registration and login
├── config/              # Django settings and configuration
├── quiz/                # Quiz engine and chapter management
├── ranking/             # Leaderboard functionality
├── scoring/             # Quiz scoring and results
├── static/              # CSS, JavaScript, and static files
├── templates/           # HTML templates
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
├── setup_admin.py       # Admin user creation script
├── create_chapters.py   # Sample chapter creation script
├── cleanup_chapters.py  # Database cleanup utility
└── README.md           # This file
```

## 👥 User Roles

### Student
- Register with name, email, class level (5-10), and password
- Take quizzes on available chapters
- View personal analytics and progress
- Check leaderboard rankings

### Administrator
- Full access to chapter and question management
- View system-wide analytics
- Monitor all student performance
- Create/edit/delete chapters and questions

## 🎓 Subjects Covered

- **Algebra** - Equations, expressions, polynomials
- **Geometry** - Shapes, angles, theorems
- **Trigonometry** - Ratios, identities, applications
- **Probability** - Events, outcomes, statistics

## 📊 Key Modules

### 1. Authentication System
- User registration with class level selection
- Secure login/logout
- Role-based access control (Student/Admin)

### 2. Quiz Engine
- Dynamic question loading from database
- 2-hour countdown timer
- Answer tracking and validation
- Automatic submission on timeout

### 3. Scoring System
- Instant score calculation
- Time tracking
- Performance messages based on score
- Historical score storage

### 4. Analytics Dashboard
- Personal dashboard for students
- System-wide dashboard for admins
- Chart.js visualizations
- Chapter-wise performance tracking

### 5. Ranking System
- Real-time leaderboard
- Class-wise rankings
- Average score calculations

### 6. Admin Panel
- Chapter CRUD operations
- Question CRUD operations
- Class-level filtering
- Bulk management capabilities

## 🔒 Security Features

- Password hashing (not stored in plain text)
- Session-based authentication
- CSRF protection
- SQL injection prevention (Django ORM)
- XSS protection

## 🌐 Browser Support

- Chrome (recommended)
- Firefox
- Safari
- Edge
- Mobile browsers (iOS Safari, Chrome Mobile)

## 📝 Default Credentials

After running `setup_admin.py`:

**Admin Account:**
- Email: `admin@mathlearning.com`
- Password: `admin123`

**Note:** Change these credentials after first login!

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👨‍💻 Author

**Sameer Jadhav**
- GitHub: [@sameeeerjadhav](https://github.com/sameeeerjadhav)

## 🙏 Acknowledgments

- Django framework for the robust backend
- Feather Icons for beautiful iconography
- Chart.js for data visualization
- All contributors and testers

## 📞 Support

If you encounter any issues or have questions:
1. Check [INSTALLATION.md](INSTALLATION.md) for setup help
2. Open an issue on GitHub
3. Contact the maintainer

## 🎯 Future Enhancements

- [ ] Add more subjects (Physics, Chemistry)
- [ ] Implement difficulty levels for questions
- [ ] Add explanation for correct answers
- [ ] Email notifications for quiz results
- [ ] Export analytics as PDF
- [ ] Mobile app version
- [ ] Multi-language support
- [ ] Dark mode theme

---

**Made with ❤️ for free education**

© 2026 Online Math Learning System. Free education for all.
