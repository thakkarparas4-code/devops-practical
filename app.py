from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    course: str
    marks: float = Field(..., ge=0, le=100)

students_db = []

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/students")
def add_student(student: Student):
    students_db.append(student)
    return {"message": "Student added", "student": student}

@app.get("/students")
def get_students(course: Optional[str] = None):
    if course:
        return [s for s in students_db if s.course.lower() == course.lower()]
    return students_db

@app.get("/students/{id}")
def get_student(id: int):
    for s in students_db:
        if s.id == id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")

@app.put("/students/{id}")
def update_student(id: int, updated_student: Student):
    for i, s in enumerate(students_db):
        if s.id == id:
            students_db[i] = updated_student
            return {"message": "Student updated", "student": updated_student}
    raise HTTPException(status_code=404, detail="Student not found")

@app.delete("/students/{id}")
def delete_student(id: int):
    for i, s in enumerate(students_db):
        if s.id == id:
            deleted = students_db.pop(i)
            return {"message": "Student deleted", "student": deleted}
    raise HTTPException(status_code=404, detail="Student not found")
@app.get("/login")
def login():
    return {"message": "Login endpoint"}