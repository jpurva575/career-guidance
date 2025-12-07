# PATHFINDER - AI-Powered Career Guidance Platform

A comprehensive career guidance platform that helps students discover their ideal career paths through AI-powered analysis and personalized recommendations.

## Features

### 🔐 Authentication System
- User registration with email validation
- Secure login with JWT authentication
- Password strength requirements (minimum 8 characters)
- Session management

### 🏠 Enhanced Home Page
- Welcome message with navigation bar
- Two quiz options: After 10th and After 12th
- Feature highlights and platform benefits
- Responsive design

### 🧠 Comprehensive Quiz System
- **After 10th Quiz**: 20 questions across 5 sections
- **After 12th Quiz**: 20 questions across 5 sections
- **Quiz Sections**:
  - Basic Info (education stream, preferred subjects)
  - Aptitude/IQ (logical reasoning, problem-solving)
  - Personality Traits (introvert/extrovert, leadership, creativity)
  - Skills & Interests (subjects, hobbies, career fields)
  - Preferences (income focus, stability, creativity, social impact)

### 🎯 AI-Powered Career Recommendations
- Machine Learning model using Random Forest algorithm
- Profile-based boosting (academic performance, interests, family income)
- Stream-specific recommendations for 12th students
- Motivational messages for students with lower marks
- Top 5 career suggestions with suitability percentages

### 📚 Skills Development Page
- Basic and advanced skills for each career
- Free and paid learning resources
- Curated sources including Khan Academy, NPTEL, Coursera, Udemy
- Interactive tabbed interface

### 👤 Enhanced Profile Management
- Editable personal information
- Academic details (10th and 12th percentages)
- Family income and interests
- Quiz history with detailed results
- Tabbed interface for easy navigation

### ℹ️ About Page
- Mission and vision statements
- Platform features and technology stack
- Contact information
- How the system works

## Technology Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript
- **Machine Learning**: scikit-learn (Random Forest)
- **Authentication**: JWT with bcrypt password hashing
- **Styling**: Custom CSS with responsive design

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd career-quiz-website
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   Open your browser and go to `http://localhost:5000`

### Database Setup
The application will automatically create the SQLite database and tables on first run. No manual database setup is required.

## Usage

### For New Users
1. Click "Register" to create a new account
2. Fill in your personal information
3. Complete your academic profile
4. Choose between "After 10th" or "After 12th" quiz
5. Answer all 20 questions honestly
6. View your personalized career recommendations
7. Explore skills development resources for your top career choices

### For Returning Users
1. Click "Login" to access your account
2. Update your profile if needed
3. Take new quizzes or view previous results
4. Explore skills development for recommended careers

## Quiz Structure

### After 10th Quiz (20 Questions)
- **Basic Info** (4 questions): Subject preferences, learning style, motivation
- **Aptitude/IQ** (4 questions): Problem-solving, logical reasoning, analytical skills
- **Personality Traits** (4 questions): Work style, leadership, creativity, self-awareness
- **Skills & Interests** (4 questions): Career fields, work environment, activities
- **Preferences** (4 questions): Career priorities, work schedule, sector preferences

### After 12th Quiz (20 Questions)
- **Basic Info** (4 questions): Stream selection, subject preferences, learning environment
- **Aptitude/IQ** (4 questions): Mathematical skills, data analysis, research abilities
- **Personality Traits** (4 questions): Work style, leadership, challenge handling, creativity
- **Skills & Interests** (4 questions): Field interests, work environment, career focus
- **Preferences** (4 questions): Career priorities, work schedule, sector preferences

## Career Mapping

The platform includes comprehensive career mapping for both educational levels:

### After 10th Careers
- **Engineering**: Diploma in Engineering, ITI courses
- **Healthcare**: Nursing, Pharmacy Assistant
- **Business**: Business Administration, Banking and Finance
- **Arts**: Fine Arts, Journalism and Mass Communication

### After 12th Careers
- **PCM Stream**: Engineering (B.Tech), Architecture, Data Science
- **PCB Stream**: Medicine (MBBS), Dentistry (BDS), Pharmacy (B.Pharm)
- **Commerce Stream**: Chartered Accountancy (CA), Business Administration (BBA), Banking and Finance
- **Arts Stream**: Law (LLB), Journalism and Mass Communication, Social Work

## AI/ML Model

- **Algorithm**: Random Forest Classifier
- **Training Data**: Career dataset with multiple intelligence types
- **Features**: 8 core intelligence areas (Linguistic, Musical, Bodily, Logical-Mathematical, Spatial-Visualization, Interpersonal, Intrapersonal, Naturalist)
- **Enhancement**: Profile-based boosting for personalized recommendations

## File Structure

```
career-quiz-website/
├── app.py                 # Main Flask application
├── models.py             # Database models
├── requirements.txt      # Python dependencies
├── career_mapping.json   # Career mapping data
├── static/
│   └── style.css        # Stylesheet
├── templates/
│   ├── home.html        # Home page
│   ├── login.html       # Login page
│   ├── register.html    # Registration page
│   ├── profile.html     # User profile page
│   ├── quiz.html        # Quiz page
│   ├── results.html     # Results page
│   ├── skills.html      # Skills development page
│   └── about.html       # About page
└── README.md            # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions, please contact:
- Email: support@pathfinder.com
- Phone: +1 (555) 123-4567

## Future Enhancements

- [ ] Integration with more comprehensive career databases
- [ ] Advanced ML models with deep learning
- [ ] Mobile app development
- [ ] Integration with educational institutions
- [ ] Real-time career market data
- [ ] Mentorship program integration
- [ ] Multi-language support
