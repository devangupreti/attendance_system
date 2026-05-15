import cv2
import numpy as np
import face_recognition
from .database import SessionLocal
from .models import Student, FaceEncoding

def enroll_student():
    cap = cv2.VideoCapture(0)
    print("Position the student's face in front of camera and press 'c' to capture")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break
        cv2.imshow("Enroll Student - Press 'c' to capture", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            boxes = face_recognition.face_locations(rgb_frame)
            if not boxes:
                print("No face detected, try again.")
                continue
            encodings = face_recognition.face_encodings(rgb_frame, boxes)
            if not encodings:
                print("Face encoding failed, try again.")
                continue
            enc = encodings[0]
            name = input("Enter student name: ").strip()
            roll_no = input("Enter roll number: ").strip()
            department = input("Enter department: ").strip()
            batch = input("Enter batch: ").strip()
            if not name or not roll_no:
                print("Name and roll number are required!")
                continue

            with SessionLocal() as db:
                # Check if roll_no already exists
                existing = db.query(Student).filter(Student.roll_no == roll_no).first()
                if existing:
                    print(f"Student with roll number {roll_no} already exists!")
                    break

                student = Student(name=name, roll_no=roll_no, department=department, batch=batch)
                db.add(student)
                db.commit()
                db.refresh(student)

                enc_bytes = enc.astype(np.float64).tobytes()
                face_encoding = FaceEncoding(student_id=student.id, vector=enc_bytes)
                db.add(face_encoding)
                db.commit()
                print(f"Student {name} enrolled successfully with ID {student.id}")
            break

    cap.release()
    cv2.destroyWindow("Enroll Student - Press 'c' to capture")
