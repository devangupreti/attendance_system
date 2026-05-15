import cv2
import numpy as np

# Load OpenCV Face Detection model
face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def detect_faces(frame):
    """Detect faces in a frame and return list of bounding boxes."""
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
    return faces


def get_face_embedding(face_img):
    """
    Extract a simple face embedding (128-D feature vector).
    Here, we flatten + normalize pixel values (lightweight approach).
    Replace with a deep model like FaceNet for production.
    """
    face_img = cv2.resize(face_img, (128, 128))  # Resize for consistency
    face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2GRAY)  # Convert to grayscale
    embedding = face_img.flatten() / 255.0  # Normalize pixel values
    return embedding


def compare_embeddings(embedding, ref_embedding, threshold=0.6):
    """
    Compare embeddings using cosine similarity.
    Returns True if similarity > threshold.
    """
    emb = np.array(embedding)
    ref = np.array(ref_embedding)

    dot = np.dot(emb, ref)
    norm = np.linalg.norm(emb) * np.linalg.norm(ref)
    similarity = dot / norm if norm > 0 else 0

    return similarity > threshold
