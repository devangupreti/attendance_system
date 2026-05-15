from datetime import datetime
from .models import AttendanceSession

def register_seen(db, sid, source):
    now = datetime.utcnow()
    session = AttendanceSession(
        student_id=sid,
        entry_time=now,
        date=now,
        source_camera=source
    )
    db.add(session)
    db.commit()  # Very important for visibility!
    return session

def sweep_exits(db):
    # Optionally update exit times for previous sessions
    pass
