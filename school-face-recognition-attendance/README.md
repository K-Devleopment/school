# School Face Recognition Attendance System

A modern web-based attendance system that uses advanced facial recognition technology to automatically mark student attendance. Built with Flask, OpenCV, and face_recognition library.

## 🚀 Features

- **Real-time Face Recognition**: Advanced AI-powered facial recognition for accurate student identification
- **Web-based Interface**: Clean and intuitive web interface for easy management
- **Student Management**: Add, edit, and manage student records with face registration
- **Automatic Attendance**: Mark attendance automatically by recognizing student faces
- **Attendance Reports**: Comprehensive reports with date filtering and export capabilities
- **User Authentication**: Secure login system for teachers and administrators
- **Responsive Design**: Works seamlessly on desktop and mobile devices
- **Real-time Camera Feed**: Live camera preview with face detection overlay

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- Python 3.7 or higher
- pip (Python package installer)
- A webcam or camera device
- Git (optional, for version control)

## ⚡ Quick Setup

### 1. Clone or Download the Project
```bash
# If you have git installed
git clone <repository-url>
cd school-face-recognition-attendance

# Or download and extract the ZIP file to your desired location
```

### 2. Install Dependencies
```bash
# Install required Python packages
pip install -r requirements.txt
```

### 3. Run the Application
```bash
# Start the Flask development server
python app.py
```

### 4. Access the Application
Open your web browser and navigate to: `http://localhost:5000`

## 🔐 Default Login Credentials

- **Username**: admin
- **Password**: admin123

> **Note**: Please change these credentials after your first login for security purposes.

## 📖 Usage Guide

### Getting Started

1. **Login**: Use the default credentials to access the system
2. **Add Students**: Go to Students → Add Student to register new students
3. **Register Faces**: For each student, click "Register Face" to capture their facial data
4. **Mark Attendance**: Use the "Mark Attendance" feature to automatically mark student attendance

### Step-by-Step Process

#### Adding a New Student
1. Navigate to **Students** → **Add Student**
2. Fill in the student information:
   - Full Name
   - Student ID (unique identifier)
   - Email (optional)
3. Click **Save** to add the student

#### Registering Student Faces
1. Go to **Students** and find the student you want to register
2. Click **Register Face** next to their name
3. Allow camera permissions when prompted
4. Position the student's face within the green frame
5. Ensure good lighting and clear visibility
6. Click **Capture** to save the face data

#### Marking Attendance
1. Go to **Mark Attendance**
2. Click **Start Camera** to begin the camera feed
3. Have students look at the camera one by one
4. Click **Capture** when a student's face is visible
5. The system will automatically recognize and mark attendance

#### Viewing Reports
1. Navigate to **Reports** → **Attendance Report**
2. Select a specific date or view all records
3. Export data if needed for further analysis

## 🏗️ Project Structure

```
school-face-recognition-attendance/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── models/               # Database models
│   ├── __init__.py
│   └── database.py       # SQLAlchemy models
├── src/                  # Source code modules
│   ├── __init__.py
│   └── face_recognition_handler.py  # Face recognition logic
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Homepage
│   ├── login.html        # Login page
│   └── attendance.html   # Attendance marking page
├── static/               # Static assets
│   ├── css/
│   │   └── main.css      # Main stylesheet
│   ├── js/
│   │   └── main.js       # JavaScript utilities
│   └── images/           # Static images
└── data/                 # Data storage
    ├── faces/            # Stored face images
    └── attendance/       # Attendance records
```

## 🔧 Configuration

### Database Configuration
The application uses SQLite by default. The database file (`attendance.db`) will be created automatically when you first run the application.

### Camera Settings
Camera settings can be adjusted in the face recognition handler:
- Resolution: 640x480 (default)
- Face detection tolerance: 0.6 (adjustable)
- Image quality: 0.8 (JPEG compression)

### Security Settings
- Secret key: Change in `app.py` for production use
- Password hashing: Uses Werkzeug secure password hashing
- Session management: Flask-Login handles user sessions

## 🚀 Deployment

### For Production Use

1. **Change Secret Key**:
   ```python
   app.config['SECRET_KEY'] = 'your-super-secret-production-key'
   ```

2. **Use Production Database**:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://user:password@localhost/attendance'
   ```

3. **Disable Debug Mode**:
   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```

4. **Use Production Server** (e.g., Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn --bind 0.0.0.0:5000 app:app
   ```

## 🔍 Troubleshooting

### Common Issues

1. **Camera Not Working**:
   - Ensure camera permissions are granted
   - Check if camera is being used by another application
   - Try refreshing the browser page

2. **Face Not Recognized**:
   - Ensure good lighting conditions
   - Make sure face is clearly visible and within frame
   - Re-register face if recognition accuracy is poor

3. **Installation Issues**:
   - Make sure you have Python 3.7+ installed
   - Try installing dlib separately: `pip install dlib`
   - For Windows users: install Microsoft Visual C++ Build Tools

4. **Database Errors**:
   - Delete `attendance.db` file and restart the application
   - Check file permissions in the project directory

### System Requirements

- **Minimum**: 4GB RAM, 2-core processor, webcam
- **Recommended**: 8GB RAM, 4-core processor, HD webcam
- **Operating System**: Windows 10/11, macOS 10.14+, or Linux Ubuntu 18.04+

## 📚 Dependencies

Key libraries used in this project:

- **Flask**: Web framework
- **Flask-SQLAlchemy**: Database ORM
- **Flask-Login**: User session management
- **OpenCV**: Computer vision library
- **face_recognition**: Face recognition library
- **dlib**: Machine learning library
- **Pillow**: Image processing
- **NumPy**: Numerical computing

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.

## 🆘 Support

If you encounter any issues or have questions:

1. Check the troubleshooting section above
2. Review the existing issues in the repository
3. Create a new issue with detailed information about the problem

## 🔮 Future Enhancements

- [ ] Multiple camera support
- [ ] Batch face registration
- [ ] Advanced reporting and analytics
- [ ] Mobile app integration
- [ ] Cloud storage support
- [ ] Real-time notifications
- [ ] Attendance scheduling
- [ ] Integration with school management systems

---

**Made with ❤️ for educational institutions**

> This system is designed to help schools and educational institutions modernize their attendance tracking process while maintaining student privacy and data security.