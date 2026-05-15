from fastapi import FastAPI
from .database import init_db, SessionLocal
from .models import Student, AttendanceSession

app = FastAPI()

@app.on_event('startup')
def startup():
    init_db()

@app.get('/students')
def list_students():
    with SessionLocal() as db:
        students = db.query(Student).all()
        return [{
            'id': s.id,
            'roll_no': s.roll_no,
            'name': s.name,
            'department': s.department,
            'batch': s.batch,
            'created_at': s.created_at
        } for s in students]

@app.get('/attendance')
def get_attendance():
    with SessionLocal() as db:
        records = db.query(AttendanceSession).all()
        return [{
            'id': rec.id,
            'student_id': rec.student_id,
            'date': rec.date,
            'entry_time': rec.entry_time,
            'exit_time': rec.exit_time,
            'source_camera': rec.source_camera
        } for rec in records]
