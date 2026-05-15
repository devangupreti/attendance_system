import cv2
import os
import json
from datetime import datetime
from .utils_image import get_face_embedding, detect_faces

DB_PATH = "face_db.json"

def register_face():
    cap = cv2.VideoCapture(0)
    print("Press SPACE to capture face")

    while True:
        ret, frame = cap.read()
        cv2.imshow("Register Face", frame)
        if cv2.waitKey(1) & 0xFF == ord(' '):
            break

    faces = detect_faces(frame)
    if not faces:
        print("No face detected!")
        return

    x, y, w, h = faces[0]
    face = frame[y:y+h, x:x+w]

    name = input("Enter name: ")
    embedding = get_face_embedding(face).tolist()

    db = {}
    if os.path.exists(DB_PATH):
        with open(DB_PATH, "r") as f:
            db = json.load(f)

    db[name] = embedding
    with open(DB_PATH, "w") as f:
        json.dump(db, f)

    print(f"✅ Registered {name}")
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    register_face()
