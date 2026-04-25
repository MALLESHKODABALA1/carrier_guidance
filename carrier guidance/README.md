# Career Guidance System

A comprehensive Django web application that provides personalized career recommendations based on user interests, skills, and education level.

## Features

- **AI-Powered Recommendations**: Hybrid recommendation system combining tag-based matching and machine learning
- **100+ Career Options**: Comprehensive database covering diverse career paths
- **User Authentication**: Complete user registration and profile management system
- **Advanced Search**: Filter careers by skills, education level, and keywords
- **Career Roadmaps**: Detailed guidance on education requirements and skill development
- **Save Results**: Bookmark and manage favorite career recommendations
- **Responsive Design**: Modern Bootstrap UI that works on all devices
- **Admin Panel**: Full Django admin interface for managing careers and data

## Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite (development)
- **Machine Learning**: Scikit-learn
- **Frontend**: Bootstrap 5.3.0
- **Icons**: Font Awesome 6.4.0

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd career-guidance
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Initialize career data**:
   ```bash
   python manage.py initialize_careers
   ```

6. **Create superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### For Users

1. **Register**: Create an account with your details
2. **Complete Profile**: Fill in your interests, subjects, skills, and education level
3. **Get Recommendations**: Receive personalized career suggestions with match scores
4. **Explore Careers**: Browse detailed information about each career
5. **Save Results**: Bookmark careers that interest you
6. **Search**: Use advanced search to find specific careers

### For Administrators

1. **Access Admin Panel**: Login to the Django admin interface
2. **Manage Careers**: Add, edit, or remove career options
3. **View Statistics**: Monitor user activity and system usage
4. **Manage Users**: Oversee user accounts and profiles

## Project Structure

```
career-guidance/
├── manage.py
├── requirements.txt
├── README.md
├── career_guidance/          # Project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── guidance/                 # Main application
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── recommendation_engine.py
│   └── management/
│       └── commands/
│           └── initialize_careers.py
└── templates/                # HTML templates
    ├── base.html
    ├── registration/
    │   ├── login.html
    │   └── register.html
    └── guidance/
        ├── index.html
        ├── form.html
        ├── result.html
        ├── career_detail.html
        ├── search.html
        ├── saved_results.html
        ├── profile.html
        └── about.html
```

## Key Components

### Models

- **Career**: Stores career information with tags, subjects, skills, and metadata
- **HigherStudy**: Educational pathways and requirements for each career
- **UserProfile**: User preferences and profile data
- **SavedResult**: User's saved career recommendations

### Recommendation Engine

The hybrid recommendation system combines:

1. **Tag-Based Matching**: Direct matching of user interests with career tags
2. **Machine Learning**: Random Forest classifier for pattern recognition
3. **Score Normalization**: Weighted scoring system for accurate recommendations

### Views

- **home()**: Landing page with system overview
- **input_form()**: User preference collection form
- **results()**: Display personalized career recommendations
- **career_detail()**: Detailed career information with roadmaps
- **search()**: Advanced career search and filtering
- **profile()**: User profile management

## Features in Detail

### Recommendation Algorithm

1. **Input Processing**: Normalizes user preferences and career data
2. **Tag Matching**: Calculates direct matches between user interests and career attributes
3. **ML Prediction**: Uses trained Random Forest for pattern-based recommendations
4. **Score Calculation**: Combines both methods with weighted scoring (70% tag-based, 30% ML)
5. **Ranking**: Sorts careers by match score and returns top recommendations

### Search Functionality

- **Text Search**: Search career names, descriptions, and tags
- **Skill Filtering**: Filter careers by required skills
- **Education Level**: Filter by minimum education requirements
- **Pagination**: Efficient handling of large result sets

### User Experience

- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **Auto-Save**: Automatically saves form progress
- **Interactive Elements**: Dynamic UI with loading states and smooth transitions
- **Accessibility**: Semantic HTML and ARIA labels for screen readers

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Copyright

© 2026 Career Guidance System. All rights reserved.

## Support

For questions or issues, please open an issue on the repository or contact the development team.

---

**Note**: This is a demonstration project. For production use, ensure proper security measures, database optimization, and deployment configuration.
