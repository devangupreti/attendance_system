import pandas as pd
import streamlit as st
from .database import SessionLocal
from .models import AttendanceSession, Student

st.title('🎓 Attendance Dashboard')

with SessionLocal() as db:
    rows = db.query(AttendanceSession, Student).join(Student, AttendanceSession.student_id == Student.id).all()
    records = [{
        'Name': stu.name,
        'Roll No': stu.roll_no,
        'Entry': sess.entry_time,
        'Exit': sess.exit_time
    } for sess, stu in rows]

df = pd.DataFrame(records)
if df.empty:
    st.warning('No attendance records found.')
else:
    st.dataframe(df)
    st.download_button('Download CSV', df.to_csv(index=False), 'attendance.csv')
