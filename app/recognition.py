import numpy as np
import pickle
import cv2
import face_recognition
from .models import FaceEncoding, Student

def load_known_encodings(db):
    encs, ids, names = [], [], []
    for encoding in db.query(FaceEncoding).all():
        enc_arr = np.frombuffer(encoding.vector, dtype=np.float64)
        encs.append(enc_arr)
        ids.append(encoding.student_id)
        student = db.query(Student).filter_by(id=encoding.student_id).first()
        names.append(student.name if student else "Unknown")
    if encs:
        encs = np.stack(encs)
    return encs, ids, names

def embed_face(frame):
    boxes = face_recognition.face_locations(frame)
    encs = face_recognition.face_encodings(frame, boxes)
    if encs:
        return boxes, encs
    return None, None

def match_face(enc, known_encs, ids, tolerance=0.45):
    if len(known_encs) == 0:
        return None, None, None
    dists = face_recognition.face_distance(known_encs, enc)
    min_idx = np.argmin(dists)
    if dists[min_idx] < tolerance:
        return ids[min_idx], dists[min_idx], min_idx
    return None, None, None
