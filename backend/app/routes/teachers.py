from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/teachers", response_model=List[schemas.Teacher])
def get_teachers(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    teachers = db.query(models.Teacher).offset(skip).limit(limit).all()
    return teachers

@router.post("/teachers", response_model=schemas.Teacher)
def create_teacher(teacher: schemas.TeacherCreate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    # Check if employee ID already exists
    db_teacher = db.query(models.Teacher).filter(models.Teacher.employee_id == teacher.employee_id).first()
    if db_teacher:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    
    # Check if email already exists
    db_teacher_email = db.query(models.Teacher).filter(models.Teacher.email == teacher.email).first()
    if db_teacher_email:
        raise HTTPException(status_code=400, detail="Email already exists")
    
    db_teacher = models.Teacher(**teacher.dict())
    db.add(db_teacher)
    db.commit()
    db.refresh(db_teacher)
    return db_teacher

@router.get("/teachers/{teacher_id}", response_model=schemas.Teacher)
def get_teacher(teacher_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if teacher is None:
        raise HTTPException(status_code=404, detail="Teacher not found")
    return teacher

@router.put("/teachers/{teacher_id}", response_model=schemas.Teacher)
def update_teacher(teacher_id: int, teacher_update: schemas.TeacherUpdate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if teacher is None:
        raise HTTPException(status_code=404, detail="Teacher not found")
    
    update_data = teacher_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(teacher, key, value)
    
    db.commit()
    db.refresh(teacher)
    return teacher

@router.delete("/teachers/{teacher_id}")
def delete_teacher(teacher_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if teacher is None:
        raise HTTPException(status_code=404, detail="Teacher not found")
    
    db.delete(teacher)
    db.commit()
    return {"message": "Teacher deleted successfully"}