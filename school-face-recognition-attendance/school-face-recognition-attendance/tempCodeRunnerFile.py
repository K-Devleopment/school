from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import cv2
import face_recognition
import numpy as np
import os
import base64
from models.database import db, User, Student, AttendanceRecord
from src.face_recognition_handler import FaceRecognitionHandler

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendance.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize face recognition handler
face_handler = FaceRecognitionHandler()

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists')
            return render_template('register.html')
        
        user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(user)
        db.session.commit()
        
        flash('Registration successful')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    students = Student.query.all()
    recent_attendance = AttendanceRecord.query.order_by(AttendanceRecord.timestamp.desc()).limit(10).all()
    return render_template('dashboard.html', students=students, recent_attendance=recent_attendance)

@app.route('/students')
@login_required
def students():
    students = Student.query.all()
    return render_template('students.html', students=students)

@app.route('/add_student', methods=['GET', 'POST'])
@login_required
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        student_id = request.form['student_id']
        email = request.form.get('email', '')
        
        if Student.query.filter_by(student_id=student_id).first():
            flash('Student ID already exists')
            return render_template('add_student.html')
        
        student = Student(
            name=name,
            student_id=student_id,
            email=email
        )
        db.session.add(student)
        db.session.commit()
        
        flash('Student added successfully')
        return redirect(url_for('students'))
    
    return render_template('add_student.html')

@app.route('/register_face/<int:student_id>')
@login_required
def register_face(student_id):
    student = Student.query.get_or_404(student_id)
    return render_template('register_face.html', student=student)

@app.route('/save_face', methods=['POST'])
@login_required
def save_face():
    data = request.json
    student_id = data['student_id']
    image_data = data['image']
    
    # Decode base64 image
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    
    # Save image and process face encoding
    student = Student.query.get(student_id)
    if face_handler.register_face(student, image_bytes):
        return jsonify({'success': True, 'message': 'Face registered successfully'})
    else:
        return jsonify({'success': False, 'message': 'Failed to register face'})

@app.route('/attendance')
@login_required
def attendance():
    return render_template('attendance.html')

@app.route('/mark_attendance', methods=['POST'])
@login_required
def mark_attendance():
    data = request.json
    image_data = data['image']
    
    # Decode base64 image
    image_data = image_data.split(',')[1]
    image_bytes = base64.b64decode(image_data)
    
    # Recognize face and mark attendance
    student = face_handler.recognize_face(image_bytes)
    
    if student:
        # Check if already marked today
        today = datetime.now().date()
        existing_record = AttendanceRecord.query.filter_by(
            student_id=student.id,
            date=today
        ).first()
        
        if existing_record:
            return jsonify({
                'success': False, 
                'message': f'Attendance already marked for {student.name} today'
            })
        
        # Mark attendance
        record = AttendanceRecord(
            student_id=student.id,
            timestamp=datetime.now(),
            date=today
        )
        db.session.add(record)
        db.session.commit()
        
        return jsonify({
            'success': True, 
            'message': f'Attendance marked for {student.name}',
            'student_name': student.name
        })
    else:
        return jsonify({'success': False, 'message': 'Face not recognized'})

@app.route('/attendance_report')
@login_required
def attendance_report():
    date_filter = request.args.get('date')
    if date_filter:
        records = AttendanceRecord.query.filter_by(date=datetime.strptime(date_filter, '%Y-%m-%d').date()).all()
    else:
        records = AttendanceRecord.query.order_by(AttendanceRecord.timestamp.desc()).all()
    
    return render_template('attendance_report.html', records=records, selected_date=date_filter)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        # Create admin user if not exists
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                email='admin@school.com',
                password_hash=generate_password_hash('admin123')
            )
            db.session.add(admin)
            db.session.commit()
    
    app.run(debug=True, host='0.0.0.0', port=5000)