from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/departments", response_model=List[schemas.Department])
def get_departments(db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    departments = db.query(models.Department).all()
    return departments

@router.post("/departments", response_model=schemas.Department)
def create_department(department: schemas.DepartmentCreate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    # Check if department code already exists
    db_department = db.query(models.Department).filter(models.Department.code == department.code).first()
    if db_department:
        raise HTTPException(status_code=400, detail="Department code already exists")
    
    db_department = models.Department(**department.dict())
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

@router.get("/departments/{department_id}", response_model=schemas.Department)
def get_department(department_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    department = db.query(models.Department).filter(models.Department.id == department_id).first()
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return department

@router.put("/departments/{department_id}", response_model=schemas.Department)
def update_department(department_id: int, department_update: schemas.DepartmentUpdate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    department = db.query(models.Department).filter(models.Department.id == department_id).first()
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    
    update_data = department_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(department, key, value)
    
    db.commit()
    db.refresh(department)
    return department

@router.delete("/departments/{department_id}")
def delete_department(department_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    department = db.query(models.Department).filter(models.Department.id == department_id).first()
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    
    # Check if department has students or teachers
    students_count = db.query(models.Student).filter(models.Student.department_id == department_id).count()
    teachers_count = db.query(models.Teacher).filter(models.Teacher.department_id == department_id).count()
    
    if students_count > 0 or teachers_count > 0:
        raise HTTPException(status_code=400, detail="Cannot delete department with existing students or teachers")
    
    db.delete(department)
    db.commit()
    return {"message": "Department deleted successfully"}