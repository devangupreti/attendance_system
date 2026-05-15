import cv2
import json
import os
import numpy as np
from datetime import datetime
from .utils_image import detect_faces, get_face_embedding, compare_embeddings

DB_PATH = "face_db.json"


# ---------------- DATABASE FUNCTIONS ----------------
def load_db():
    """Load face database or create a new one if missing."""
    if not os.path.exists(DB_PATH):
        return {"names": [], "embeddings": [], "logs": []}  # Initialize

    with open(DB_PATH, "r") as f:
        db = json.load(f)

    # Ensure keys exist
    if "names" not in db:
        db["names"] = []
    if "embeddings" not in db:
        db["embeddings"] = []
    if "logs" not in db:
        db["logs"] = []

    return db


def save_db(db):
    """Save database to JSON file."""
    with open(DB_PATH, "w") as f:
        json.dump(db, f, indent=4)


def log_attendance(name):
    """Log attendance with timestamp."""
    db = load_db()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    db["logs"].append({"name": name, "time": timestamp})
    save_db(db)
    print(f"[INFO] Logged attendance for {name} at {timestamp}")


# ---------------- FACE REGISTRATION ----------------
def register_face_interactive(frame):
    """Register a face interactively from the current frame."""
    db = load_db()
    faces = detect_faces(frame)

    if faces is None or len(faces) == 0:
        print("[WARN] No face detected. Try again.")
        return
    if len(faces) > 1:
        print("[WARN] Multiple faces detected. Please show one face.")
        return

    (x, y, w, h) = faces[0]
    face = frame[y:y+h, x:x+w]
    embedding = get_face_embedding(face)

    name = input("[INPUT] Enter name for this face: ").strip()
    if name == "":
        print("[WARN] Empty name, registration cancelled.")
        return

    db["names"].append(name)
    db["embeddings"].append(embedding.tolist())  # Convert to list for JSON
    save_db(db)
    print(f"[INFO] Face registered successfully for {name}!")


# ---------------- FACE RECOGNITION ----------------
def recognize_face(frame):
    """Recognize a face in the frame and log attendance."""
    db = load_db()
    faces = detect_faces(frame)
    if faces is None or len(faces) == 0:
        return frame

    for (x, y, w, h) in faces:
        face = frame[y:y+h, x:x+w]
        embedding = get_face_embedding(face)

        # Match face
        name = "Unknown"
        if db["embeddings"]:
            similarities = [
                compare_embeddings(np.array(embedding), np.array(e))
                for e in db["embeddings"]
            ]
            best_match_idx = int(np.argmax(similarities))
            if similarities[best_match_idx] > 0.6:  # Threshold
                name = db["names"][best_match_idx]
                log_attendance(name)

        # Draw box and name
        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    return frame


# ---------------- CAMERA LOOP ----------------
def start_camera():
    cap = cv2.VideoCapture(0)
    print("[INFO] Press 'R' to register face, 'Q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("[ERROR] Failed to grab frame.")
            break

        frame = cv2.flip(frame, 1)  # Mirror effect for natural view
        frame = recognize_face(frame)
        cv2.imshow("Attendance System", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("[INFO] Quitting.")
            break
        elif key == ord('r'):
            print("[INFO] Registering face...")
            register_face_interactive(frame)

    cap.release()
    cv2.destroyAllWindows()


# ---------------- MAIN ENTRY ----------------
if __name__ == "__main__":
    start_camera()
