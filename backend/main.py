from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from .database import init_db, get_connection

app = FastAPI(title="Student Academic Record System")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True,
                   allow_methods=["*"], allow_headers=["*"])
init_db()

class Student(BaseModel):
    roll_no: str
    name: str
    course: str
    year: str
    semester: str
    subject: str
    marks: float
    attendance: float
    grade: Optional[str] = None

def calculate_grade(marks):
    if marks >= 90: return "A+"
    if marks >= 80: return "A"
    if marks >= 70: return "B+"
    if marks >= 60: return "B"
    if marks >= 50: return "C"
    if marks >= 40: return "D"
    return "F"

@app.get("/")
def home():
    return {"message": "Student Academic Record System API is running"}

@app.get("/records")
def get_records():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM academic_records ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/records")
def add_record(student: Student):
    grade = student.grade or calculate_grade(student.marks)
    conn = get_connection()
    cur = conn.execute("""INSERT INTO academic_records
        (roll_no,name,course,year,semester,subject,marks,attendance,grade)
        VALUES (?,?,?,?,?,?,?,?,?)""",
        (student.roll_no,student.name,student.course,student.year,student.semester,
         student.subject,student.marks,student.attendance,grade))
    conn.commit()
    record_id = cur.lastrowid
    conn.close()
    return {"message":"Academic record added successfully","id":record_id,"grade":grade}

@app.put("/records/{record_id}")
def update_record(record_id: int, student: Student):
    grade = student.grade or calculate_grade(student.marks)
    conn = get_connection()
    cur = conn.execute("""UPDATE academic_records SET roll_no=?,name=?,course=?,year=?,
        semester=?,subject=?,marks=?,attendance=?,grade=? WHERE id=?""",
        (student.roll_no,student.name,student.course,student.year,student.semester,
         student.subject,student.marks,student.attendance,grade,record_id))
    conn.commit()
    conn.close()
    if cur.rowcount == 0: raise HTTPException(404, "Record not found")
    return {"message":"Record updated successfully"}

@app.delete("/records/{record_id}")
def delete_record(record_id: int):
    conn = get_connection()
    cur = conn.execute("DELETE FROM academic_records WHERE id=?", (record_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0: raise HTTPException(404, "Record not found")
    return {"message":"Record deleted successfully"}
