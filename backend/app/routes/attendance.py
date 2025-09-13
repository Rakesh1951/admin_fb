from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from typing import List
from datetime import date, datetime, timedelta
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/attendance", response_model=List[schemas.Attendance])
def get_attendance(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).offset(skip).limit(limit).all()
    return attendance

@router.post("/attendance", response_model=schemas.Attendance)
def create_attendance(attendance: schemas.AttendanceCreate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    # Check if attendance already exists for this student, subject, and date
    existing_attendance = db.query(models.Attendance).filter(
        and_(
            models.Attendance.student_id == attendance.student_id,
            models.Attendance.subject_id == attendance.subject_id,
            models.Attendance.date == attendance.date
        )
    ).first()
    
    if existing_attendance:
        raise HTTPException(status_code=400, detail="Attendance already recorded for this date")
    
    db_attendance = models.Attendance(**attendance.dict())
    db.add(db_attendance)
    db.commit()
    db.refresh(db_attendance)
    return db_attendance

@router.get("/attendance/{attendance_id}", response_model=schemas.Attendance)
def get_attendance_record(attendance_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).filter(models.Attendance.id == attendance_id).first()
    if attendance is None:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    return attendance

@router.put("/attendance/{attendance_id}", response_model=schemas.Attendance)
def update_attendance(attendance_id: int, attendance_update: schemas.AttendanceUpdate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).filter(models.Attendance.id == attendance_id).first()
    if attendance is None:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    
    update_data = attendance_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(attendance, key, value)
    
    db.commit()
    db.refresh(attendance)
    return attendance

@router.delete("/attendance/{attendance_id}")
def delete_attendance(attendance_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).filter(models.Attendance.id == attendance_id).first()
    if attendance is None:
        raise HTTPException(status_code=404, detail="Attendance record not found")
    
    db.delete(attendance)
    db.commit()
    return {"message": "Attendance record deleted successfully"}

@router.get("/attendance/student/{student_id}", response_model=List[schemas.Attendance])
def get_student_attendance(student_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).filter(models.Attendance.student_id == student_id).all()
    return attendance

@router.get("/attendance/subject/{subject_id}", response_model=List[schemas.Attendance])
def get_subject_attendance(subject_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    attendance = db.query(models.Attendance).filter(models.Attendance.subject_id == subject_id).all()
    return attendance

@router.get("/attendance/today-percentage")
def get_today_attendance_percentage(db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    today = date.today()
    
    total_records = db.query(models.Attendance).filter(models.Attendance.date == today).count()
    if total_records == 0:
        return {"percentage": 0.0}
    
    present_records = db.query(models.Attendance).filter(
        and_(models.Attendance.date == today, models.Attendance.is_present == True)
    ).count()
    
    percentage = (present_records / total_records) * 100
    return {"percentage": round(percentage, 2)}

@router.get("/attendance/trend")
def get_attendance_trend(days: int = 7, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    end_date = date.today()
    start_date = end_date - timedelta(days=days-1)
    
    trend_data = []
    current_date = start_date
    
    while current_date <= end_date:
        total_records = db.query(models.Attendance).filter(models.Attendance.date == current_date).count()
        if total_records > 0:
            present_records = db.query(models.Attendance).filter(
                and_(models.Attendance.date == current_date, models.Attendance.is_present == True)
            ).count()
            percentage = (present_records / total_records) * 100
        else:
            percentage = 0.0
        
        trend_data.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "percentage": round(percentage, 2)
        })
        
        current_date += timedelta(days=1)
    
    return trend_data