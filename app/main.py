from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student Management API")

class Student(BaseModel):
    nama: str
    npm: str
    prodi: str

students = {
    1: {
        "id": 1,
        "nama": "Muhammad Al Azizi",
        "npm": "2308107010044",
        "prodi": "Informatika"
    }
}

@app.get("/")
def root():
    return {"message": "Student Management API"}

@app.get("/students")
def get_students():
    return list(students.values())

@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    return students[student_id]

@app.post("/students", status_code=201)
def create_student(student: Student):
    new_id = max(students.keys(), default=0) + 1
    data = {"id": new_id, **student.model_dump()}
    students[new_id] = data
    return data

@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    students[student_id] = {"id": student_id, **student.model_dump()}
    return students[student_id]

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(status_code=404, detail="Student not found")
    del students[student_id]
    return {"message": "Data mahasiswa berhasil dihapus"}
