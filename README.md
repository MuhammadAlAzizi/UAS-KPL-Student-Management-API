# UAS KPL - Student Management API

## Menjalankan Project

1. Install dependency
pip install -r requirements.txt

2. Jalankan server
uvicorn app.main:app --reload

3. Buka:
http://127.0.0.1:8000/docs

## Endpoint
GET /students
GET /students/{id}
POST /students
PUT /students/{id}
DELETE /students/{id}
