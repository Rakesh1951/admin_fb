from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/students", response_model=List[schemas.Student])
def get_students(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    students = db.query(models.Student).offset(skip).limit(limit).all()
    return students

@router.post("/students", response_model=schemas.Student)
def create_student(student: schemas.StudentCreate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    # Check if student ID already exists
    db_student = db.query(models.Student).filter(models.Student.student_id == student.student_id).first()
    if db_student:
        raise HTTPException(status_code=400, detail="Student ID already exists")
    
    # Check if email already exists
    db_student_email = db.query(models.Student).filter(models.Student.email == student.email).first()
    if db_student_email:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    db_student = models.Student(**student.dict())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student

@router.get("/students/{student_id}", response_model=schemas.Student)
def get_student(student_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.put("/students/{student_id}", response_model=schemas.Student)
def update_student(student_id: int, student_update: schemas.StudentUpdate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    update_data = student_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(student, key, value)
    
    db.commit()
    db.refresh(student)
    return student

@router.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}

@router.get("/students/by-department/{department_id}", response_model=List[schemas.Student])
def get_students_by_department(department_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    students = db.query(models.Student).filter(models.Student.department_id == department_id).all()
    return students