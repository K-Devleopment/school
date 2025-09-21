import cv2
import face_recognition
import numpy as np
import json
import os
from PIL import Image
import io
from models.database import db, Student

class FaceRecognitionHandler:
    def __init__(self, tolerance=0.6):
        self.tolerance = tolerance
        self.known_face_encodings = []
        self.known_face_ids = []
        self.load_known_faces()

    def load_known_faces(self):
        """Load all registered faces from the database"""
        students = Student.query.filter(Student.face_encoding.isnot(None)).all()
        self.known_face_encodings = []
        self.known_face_ids = []
        
        for student in students:
            try:
                encoding = json.loads(student.face_encoding)
                self.known_face_encodings.append(np.array(encoding))
                self.known_face_ids.append(student.id)
            except (json.JSONDecodeError, TypeError):
                print(f"Error loading face encoding for student {student.name}")

    def register_face(self, student, image_bytes):
        """Register a new face for a student"""
        try:
            # Convert bytes to numpy array
            nparr = np.frombuffer(image_bytes, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                return False

            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Find face locations and encodings
            face_locations = face_recognition.face_locations(rgb_image)
            
            if len(face_locations) == 0:
                print("No face detected in the image")
                return False
            
            if len(face_locations) > 1:
                print("Multiple faces detected. Please ensure only one face is visible.")
                return False
            
            # Get face encoding
            face_encodings = face_recognition.face_encodings(rgb_image, face_locations)
            
            if len(face_encodings) == 0:
                print("Could not encode the face")
                return False
            
            face_encoding = face_encodings[0]
            
            # Save the encoding to the database
            encoding_json = json.dumps(face_encoding.tolist())
            student.face_encoding = encoding_json
            
            # Save the image
            image_filename = f"student_{student.id}_{student.student_id}.jpg"
            image_path = os.path.join("data", "faces", image_filename)
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(image_path), exist_ok=True)
            
            # Save image
            cv2.imwrite(image_path, image)
            student.photo_path = image_path
            
            db.session.commit()
            
            # Reload known faces
            self.load_known_faces()
            
            return True
            
        except Exception as e:
            print(f"Error registering face: {str(e)}")
            return False

    def recognize_face(self, image_bytes):
        """Recognize a face from image bytes"""
        try:
            # Convert bytes to numpy array
            nparr = np.frombuffer(image_bytes, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                return None

            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Find face locations and encodings
            face_locations = face_recognition.face_locations(rgb_image)
            face_encodings = face_recognition.face_encodings(rgb_image, face_locations)
            
            if len(face_encodings) == 0:
                return None
            
            # Check each face found in the image
            for face_encoding in face_encodings:
                # Compare with known faces
                matches = face_recognition.compare_faces(
                    self.known_face_encodings, 
                    face_encoding, 
                    tolerance=self.tolerance
                )
                
                face_distances = face_recognition.face_distance(
                    self.known_face_encodings, 
                    face_encoding
                )
                
                if True in matches:
                    # Find the best match
                    best_match_index = np.argmin(face_distances)
                    if matches[best_match_index]:
                        student_id = self.known_face_ids[best_match_index]
                        student = Student.query.get(student_id)
                        return student
            
            return None
            
        except Exception as e:
            print(f"Error recognizing face: {str(e)}")
            return None

    def get_face_confidence(self, image_bytes, student_id):
        """Get confidence score for a specific student's face"""
        try:
            student = Student.query.get(student_id)
            if not student or not student.face_encoding:
                return 0.0
            
            known_encoding = np.array(json.loads(student.face_encoding))
            
            # Convert bytes to numpy array
            nparr = np.frombuffer(image_bytes, np.uint8)
            image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if image is None:
                return 0.0

            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Find face encodings
            face_encodings = face_recognition.face_encodings(rgb_image)
            
            if len(face_encodings) == 0:
                return 0.0
            
            # Calculate distance (lower is better)
            face_distance = face_recognition.face_distance([known_encoding], face_encodings[0])[0]
            
            # Convert distance to confidence (0-100%)
            confidence = max(0, (1 - face_distance) * 100)
            
            return confidence
            
        except Exception as e:
            print(f"Error calculating confidence: {str(e)}")
            return 0.0

    def update_tolerance(self, new_tolerance):
        """Update the face recognition tolerance"""
        self.tolerance = new_tolerance

    def delete_student_face(self, student_id):
        """Delete a student's face data"""
        try:
            student = Student.query.get(student_id)
            if student:
                # Remove image file if exists
                if student.photo_path and os.path.exists(student.photo_path):
                    os.remove(student.photo_path)
                
                # Clear database fields
                student.face_encoding = None
                student.photo_path = None
                db.session.commit()
                
                # Reload known faces
                self.load_known_faces()
                
                return True
        except Exception as e:
            print(f"Error deleting student face: {str(e)}")
        
        return False