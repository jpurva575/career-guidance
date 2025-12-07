
from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import os
import json
from functools import wraps
from models import db, User, QuizResult, Career
from datetime import datetime

# Create Flask app
app = Flask(__name__)

# Configuration - try MySQL first, fallback to SQLite
try:
    from config import config
    config_name = os.environ.get('FLASK_ENV', 'development')
    app.config.from_object(config[config_name])
    print("✅ Using MySQL configuration")
except Exception as e:
    print(f"⚠️  MySQL config not available, using SQLite: {e}")
    app.config['SECRET_KEY'] = 'pathfinder_secret_key_2024'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///career_quiz.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Create tables
with app.app_context():
    try:
        db.create_all()
        print("✅ Database tables created successfully")
    except Exception as e:
        print(f"⚠️  Database setup warning: {e}")

# Authentication decorator
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function



# Load career mapping
def load_career_mapping():
    with open('career_mapping.json', 'r') as f:
        return json.load(f)

career_mapping = load_career_mapping()

# Load and preprocess dataset
csv_path = os.path.join(os.path.dirname(__file__), 'Dataset Project 404.csv')
df = pd.read_csv(csv_path, header=0, dtype=str)
df.columns = [col.strip() for col in df.columns]
quiz_cols = [f'Q{i}' for i in range(1, 15)]
career_col = 'Job profession'

def encode_answers(row):
    encoded = []
    for q in quiz_cols:
        val = str(row[q]).strip().upper()
        if val in ['A', 'B', 'C', 'D']:
            encoded.append(ord(val) - ord('A'))
        elif val.isdigit():
            num = int(val)
            encoded.append(num % 4)
        else:
            encoded.append(0)
    return encoded

X = df.apply(encode_answers, axis=1, result_type='expand')
y = df[career_col].astype(str)

# Train Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X, y)

# Enhanced career recommendation function
def get_career_recommendations(answers, quiz_type, user_profile):
    """Get career recommendations based on quiz answers and user profile"""
    encoded = [(ord(a.upper()) - ord('A')) if a else 0 for a in answers[:14]]
    
    probs = rf.predict_proba([encoded])[0]
    careers = rf.classes_
    base_results = list(zip(careers, (probs*100).round(2)))
    
    boosted = []
    for career, percent in base_results:
        boost = 0
        
        if user_profile.interests and user_profile.interests.lower() in career.lower():
            boost += 15
        
        if quiz_type == 'after_12th' and user_profile.twelfth_percent and user_profile.twelfth_percent >= 80:
            boost += 10
        elif quiz_type == 'after_10th' and user_profile.tenth_percent and user_profile.tenth_percent >= 80:
            boost += 10
        
        if user_profile.family_income and 'high' in user_profile.family_income.lower():
            boost += 5
        
        if quiz_type == 'after_12th':
            stream = answers[0] if answers else 'A'
            stream_map = {'A': 'PCM', 'B': 'PCB', 'C': 'Commerce', 'D': 'Arts'}
            user_stream = stream_map.get(stream, 'PCM')
            
            if user_stream in career.lower() or any(user_stream in cat for cat in career_mapping['after_12th'].keys()):
                boost += 8
        
        boosted.append((career, min(percent + boost, 100)))
    
    boosted = sorted(boosted, key=lambda x: -x[1])[:5]
    
    motivational_message = ""
    if quiz_type == 'after_12th' and user_profile.twelfth_percent and user_profile.twelfth_percent < 60:
        motivational_message = "Don't worry about your current marks! Many successful people started with similar scores. Consider diploma courses, skill-based training, or alternative pathways to achieve your career goals."
    elif quiz_type == 'after_10th' and user_profile.tenth_percent and user_profile.tenth_percent < 60:
        motivational_message = "Your 10th marks don't define your future! Focus on developing practical skills, consider ITI courses, or explore vocational training programs that match your interests."
    
    return boosted, motivational_message

# Routes (same as before)
@app.route('/')
def home():
    user = None
    if 'user_id' in session:
        user = User.query.get(session['user_id'])
    return render_template('home.html', user=user)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        if not all([name, email, password, confirm_password]):
            flash('All fields are required', 'error')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Passwords do not match', 'error')
            return render_template('register.html')
        
        if len(password) < 8:
            flash('Password must be at least 8 characters long', 'error')
            return render_template('register.html')
        
        if '@' not in email or '.' not in email.split('@')[1]:
            flash('Please enter a valid email address', 'error')
            return render_template('register.html')
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return render_template('register.html')
        
        user = User(name=name, email=email)
        user.set_password(password)
        
        try:
            db.session.add(user)
            db.session.commit()
            session['user_id'] = user.id
            flash('Registration successful!', 'success')
            return redirect(url_for('home'))
        except Exception as e:
            db.session.rollback()
            flash('Registration failed. Please try again.', 'error')
            return render_template('register.html')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        if not all([email, password]):
            flash('Email and password are required', 'error')
            return render_template('login.html')
        
        user = User.query.filter_by(email=email).first()
        
        if user and user.check_password(password):
            session['user_id'] = user.id
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Invalid email or password', 'error')
            return render_template('login.html')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    flash('You have been logged out', 'info')
    return redirect(url_for('home'))

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        user.name = request.form.get('name', user.name)
        user.phone = request.form.get('phone', user.phone)
        user.dob = datetime.strptime(request.form.get('dob'), '%Y-%m-%d').date() if request.form.get('dob') else user.dob
        user.tenth_percent = float(request.form.get('tenth_percent')) if request.form.get('tenth_percent') else user.tenth_percent
        user.twelfth_percent = float(request.form.get('twelfth_percent')) if request.form.get('twelfth_percent') else user.twelfth_percent
        user.family_income = request.form.get('family_income', user.family_income)
        user.interests = request.form.get('interests', user.interests)
        
        try:
            db.session.commit()
            flash('Profile updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Failed to update profile. Please try again.', 'error')
    
    quiz_results = QuizResult.query.filter_by(user_id=user.id).order_by(QuizResult.created_at.desc()).all()
    return render_template('profile.html', user=user, quiz_results=quiz_results)

@app.route('/quiz/<quiz_type>')
@login_required
def quiz(quiz_type):
    if quiz_type not in ['after_10th', 'after_12th']:
        flash('Invalid quiz type', 'error')
        return redirect(url_for('home'))
    
    questions = get_quiz_questions(quiz_type)
    return render_template('quiz.html', quiz_questions=questions, quiz_type=quiz_type)

def get_quiz_questions(quiz_type):
    if quiz_type == 'after_10th':
        from quiz_10th import quiz_questions_10th
        return quiz_questions_10th
    elif quiz_type == 'after_12th':
        from quiz_12th import quiz_questions_12th
        return quiz_questions_12th
    else:
        return []
@app.route('/results', methods=['POST'])
@login_required
def results():
    quiz_type = request.form.get('quiz_type')
    answers = [request.form.get(f'q{i}') for i in range(1, 21)]
    answers = answers[:14]  # Use only first 14 answers for prediction
    
    if not all(answers):
        flash('Please answer all questions', 'error')
        return redirect(url_for('quiz', quiz_type=quiz_type))
    
    user = User.query.get(session['user_id'])
    results, motivational_message = get_career_recommendations(answers, quiz_type, user)
    
    quiz_result = QuizResult(
        user_id=user.id,
        quiz_type=quiz_type,
        answers=json.dumps(answers),
        results=json.dumps(results)
    )
    
    try:
        db.session.add(quiz_result)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        flash('Failed to save quiz result', 'error')
    
    return render_template('results.html', results=results, quiz_type=quiz_type, motivational_message=motivational_message)

@app.route('/skills/<career_name>')
@login_required
def skills(career_name):
    career_skills = {
        'Engineer': {
            'basic_skills': ['Mathematics', 'Physics', 'Problem Solving', 'Logical Thinking'],
            'recommended_skills': ['Programming', 'CAD Design', 'Project Management', 'Data Analysis'],
            'sources': {
                'free': ['Khan Academy', 'NPTEL', 'YouTube - Engineering Channels', 'MIT OpenCourseWare'],
                'paid': ['Coursera - Engineering Courses', 'Udemy - Technical Skills', 'edX - University Courses']
            }
        },
        'Doctor': {
            'basic_skills': ['Biology', 'Chemistry', 'Communication', 'Empathy'],
            'recommended_skills': ['Medical Terminology', 'Patient Care', 'Diagnosis', 'Medical Ethics'],
            'sources': {
                'free': ['Khan Academy Medicine', 'NPTEL Medical Courses', 'YouTube Medical Channels'],
                'paid': ['Coursera Medical Courses', 'Udemy Healthcare', 'Medical School Prep Courses']
            }
        },
        'Teacher': {
            'basic_skills': ['Subject Knowledge', 'Communication', 'Patience', 'Creativity'],
            'recommended_skills': ['Classroom Management', 'Educational Psychology', 'Curriculum Design', 'Technology Integration'],
            'sources': {
                'free': ['Khan Academy', 'NPTEL Education', 'YouTube Teaching Channels', 'Open Educational Resources'],
                'paid': ['Coursera Education', 'Udemy Teaching', 'Teacher Training Programs']
            }
        }
    }
    
    skills_data = career_skills.get(career_name, {
        'basic_skills': ['Communication', 'Problem Solving', 'Time Management', 'Teamwork'],
        'recommended_skills': ['Industry Knowledge', 'Technical Skills', 'Leadership', 'Continuous Learning'],
        'sources': {
            'free': ['Khan Academy', 'NPTEL', 'YouTube', 'Open Educational Resources'],
            'paid': ['Coursera', 'Udemy', 'LinkedIn Learning', 'Professional Courses']
        }
    })
    
    return render_template('skills.html', career_name=career_name, skills_data=skills_data)

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == '__main__':
    print("🚀 Starting PATHFINDER Career Guidance Platform...")
    print("=" * 50)
    print("📊 Database: SQLite (MySQL available with proper setup)")
    print("🌐 URL: http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)
