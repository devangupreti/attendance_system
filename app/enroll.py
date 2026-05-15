import face_recognition
import cv2
import numpy as np
from .database import SessionLocal, init_db
from .models import Student, FaceEncoding

def enroll_student(name, roll_no, department, batch):
    cap = cv2.VideoCapture(0)
    print("Position face and press 's' to capture")
    while True:
        ret, frame = cap.read()
        cv2.imshow("Capture Face", frame)
        if cv2.waitKey(1) & 0xFF == ord('s'):
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            boxes = face_recognition.face_locations(rgb)
            if not boxes:
                print("No face detected, try again.")
                continue
            enc = face_recognition.face_encodings(rgb, boxes)
            with SessionLocal() as db:
                student = Student(name=name, roll_no=roll_no, department=department, batch=batch)
                db.add(student)
                db.commit()
                db.refresh(student)
                enc_bytes = enc.astype(np.float64).tobytes()
                face_encoding = FaceEncoding(student_id=student.id, vector=enc_bytes)
                db.add(face_encoding)
                db.commit()
            print("Enrolled successfully!")
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    # Example usage, replace with UI or argument parsing as needed
    enroll_student("Alice", "CS101", "CSE", "2021")
