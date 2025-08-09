# TodoApp - Beautiful Django Todo Application

A modern, feature-rich todo application built with Django and Bootstrap 5. This application provides a beautiful and intuitive interface for managing tasks with advanced features like priority management, due date tracking, and progress insights.

## 🚀 Features

### Core Features
- **User Authentication**: Secure login/registration system
- **Todo Management**: Create, read, update, and delete todos
- **Priority Levels**: High, Medium, and Low priority classification
- **Status Tracking**: Pending, In Progress, and Completed statuses
- **Due Date Management**: Set and track due dates with overdue notifications
- **Search & Filter**: Advanced search and filtering capabilities
- **Progress Tracking**: Visual progress indicators and statistics

### UI/UX Features
- **Modern Design**: Beautiful Bootstrap 5 interface with gradient backgrounds
- **Responsive Layout**: Works perfectly on desktop, tablet, and mobile
- **Interactive Elements**: Smooth animations and hover effects
- **Real-time Updates**: AJAX-powered completion toggles
- **Visual Indicators**: Color-coded priorities and status badges
- **Dashboard Analytics**: Comprehensive statistics and insights

### Technical Features
- **Django 4.2**: Latest Django framework with best practices
- **Crispy Forms**: Beautiful form rendering with Bootstrap styling
- **SQLite Database**: Lightweight and portable database
- **Admin Interface**: Full-featured Django admin panel
- **CSRF Protection**: Secure form handling
- **User-specific Data**: Each user sees only their own todos

## 📋 Requirements

- Python 3.8+
- Django 4.2.7
- Bootstrap 5.3.0
- Crispy Forms 2.0
- Crispy Bootstrap 5 0.7

## 🛠️ Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-app
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser (Optional)
```bash
python manage.py createsuperuser
```

### 6. Run Development Server
```bash
python manage.py runserver
```

### 7. Access the Application
Open your browser and navigate to `http://127.0.0.1:8000/`

## 🎯 Usage Guide

### Getting Started
1. **Register an Account**: Click "Register" to create a new account
2. **Login**: Sign in with your credentials
3. **Dashboard**: View your todo statistics and recent activities
4. **Create Todos**: Click "New Todo" to add your first task

### Managing Todos
- **Create**: Fill out the form with title, description, due date, priority, and status
- **Edit**: Click the edit button on any todo card
- **Complete**: Toggle the completion checkbox or switch
- **Delete**: Use the delete button (with confirmation)
- **Search**: Use the search bar to find specific todos
- **Filter**: Filter by priority or status using the dropdown menus

### Dashboard Features
- **Statistics Cards**: View total, completed, pending, and overdue todos
- **Progress Bar**: Visual representation of completion rate
- **Priority Breakdown**: See distribution of high, medium, and low priority todos
- **Recent Todos**: Quick access to your latest tasks
- **Upcoming Deadlines**: View todos due soon

## 📁 Project Structure

```
todo-app/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md               # Project documentation
├── todo_project/           # Main Django project
│   ├── __init__.py
│   ├── settings.py         # Django settings
│   ├── urls.py            # Main URL configuration
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── todo_app/              # Todo application
│   ├── __init__.py
│   ├── admin.py           # Admin interface
│   ├── apps.py            # App configuration
│   ├── forms.py           # Form definitions
│   ├── models.py          # Database models
│   ├── urls.py            # App URL patterns
│   └── views.py           # View functions
└── templates/             # HTML templates
    ├── base.html          # Base template
    ├── registration/      # Authentication templates
    │   └── login.html
    └── todo_app/         # Todo app templates
        ├── dashboard.html
        ├── todo_list.html
        ├── todo_form.html
        ├── todo_detail.html
        ├── todo_confirm_delete.html
        └── register.html
```

## 🎨 Design Features

### Color Scheme
- **Primary**: Indigo (#6366f1)
- **Secondary**: Purple (#8b5cf6)
- **Success**: Green (#10b981)
- **Warning**: Amber (#f59e0b)
- **Danger**: Red (#ef4444)

### Visual Elements
- **Gradient Background**: Beautiful purple gradient
- **Glass Morphism**: Translucent cards with backdrop blur
- **Smooth Animations**: Hover effects and transitions
- **Bootstrap Icons**: Modern iconography throughout
- **Responsive Grid**: Adaptive layout for all screen sizes

## 🔧 Customization

### Adding New Features
1. **Models**: Add fields to `Todo` model in `models.py`
2. **Forms**: Update `TodoForm` in `forms.py`
3. **Views**: Add new view functions in `views.py`
4. **URLs**: Add URL patterns in `urls.py`
5. **Templates**: Create new template files
6. **Admin**: Update admin interface in `admin.py`

### Styling Customization
- **CSS Variables**: Modify colors in `base.html`
- **Bootstrap Classes**: Use Bootstrap utility classes
- **Custom CSS**: Add styles to the `<style>` section in `base.html`

## 🚀 Deployment

### Production Setup
1. **Environment Variables**: Set `DEBUG=False` and configure `SECRET_KEY`
2. **Database**: Use PostgreSQL or MySQL for production
3. **Static Files**: Configure static file serving
4. **Web Server**: Use Nginx with Gunicorn
5. **HTTPS**: Set up SSL certificates

### Example Production Settings
```python
DEBUG = False
SECRET_KEY = 'your-secret-key-here'
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'todoapp_db',
        'USER': 'todoapp_user',
        'PASSWORD': 'your-password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- **Django**: The web framework for perfectionists with deadlines
- **Bootstrap**: The world's most popular CSS framework
- **Bootstrap Icons**: Free, high quality, icon library
- **Crispy Forms**: Beautiful Django forms

## 📞 Support

If you have any questions or need help with the application, please open an issue on GitHub or contact the development team.

---

**Built with ❤️ using Django and Bootstrap** 