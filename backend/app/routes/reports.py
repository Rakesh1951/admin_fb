from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from datetime import date, timedelta
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/dashboard/stats", response_model=schemas.DashboardStats)
def get_dashboard_stats(db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    # Count totals
    total_students = db.query(models.Student).filter(models.Student.is_active == True).count()
    total_teachers = db.query(models.Teacher).filter(models.Teacher.is_active == True).count()
    total_departments = db.query(models.Department).count()
    total_subjects = db.query(models.Subject).count()
    
    # Today's attendance percentage
    today = date.today()
    today_total = db.query(models.Attendance).filter(models.Attendance.date == today).count()
    today_present = db.query(models.Attendance).filter(
        and_(models.Attendance.date == today, models.Attendance.is_present == True)
    ).count()
    
    today_attendance_percentage = (today_present / today_total * 100) if today_total > 0 else 0.0
    
    # Pending tasks count
    pending_tasks = db.query(models.Task).filter(models.Task.status == models.TaskStatus.PENDING).count()
    
    # Upcoming classes (placeholder)
    upcoming_classes = 5  # This would be calculated based on timetable
    
    return schemas.DashboardStats(
        total_students=total_students,
        total_teachers=total_teachers,
        total_departments=total_departments,
        total_subjects=total_subjects,
        today_attendance_percentage=round(today_attendance_percentage, 2),
        pending_tasks=pending_tasks,
        upcoming_classes=upcoming_classes
    )

@router.get("/reports/attendance-trend")
def get_attendance_trend_report(days: int = 30, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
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
        
        trend_data.append(schemas.AttendanceTrend(
            date=current_date.strftime("%Y-%m-%d"),
            percentage=round(percentage, 2)
        ))
        
        current_date += timedelta(days=1)
    
    return trend_data

@router.get("/reports/subject-performance")
def get_subject_performance_report(db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    subjects = db.query(models.Subject).all()
    performance_data = []
    
    for subject in subjects:
        total_records = db.query(models.Attendance).filter(models.Attendance.subject_id == subject.id).count()
        if total_records > 0:
            present_records = db.query(models.Attendance).filter(
                and_(models.Attendance.subject_id == subject.id, models.Attendance.is_present == True)
            ).count()
            percentage = (present_records / total_records) * 100
        else:
            percentage = 0.0
        
        performance_data.append(schemas.SubjectPerformance(
            subject_name=subject.name,
            attendance_percentage=round(percentage, 2)
        ))
    
    return performance_data

@router.get("/reports/student-performance/{student_id}")
def get_student_performance_report(student_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    total_attendance = db.query(models.Attendance).filter(models.Attendance.student_id == student_id).count()
    present_attendance = db.query(models.Attendance).filter(
        and_(models.Attendance.student_id == student_id, models.Attendance.is_present == True)
    ).count()
    
    attendance_percentage = (present_attendance / total_attendance * 100) if total_attendance > 0 else 0.0
    
    return {
        "student": student,
        "total_classes": total_attendance,
        "classes_attended": present_attendance,
        "attendance_percentage": round(attendance_percentage, 2)
    }

@router.get("/reports/teacher-workload/{teacher_id}")
def get_teacher_workload_report(teacher_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    teacher = db.query(models.Teacher).filter(models.Teacher.id == teacher_id).first()
    if not teacher:
        raise HTTPException(status_code=404, detail="Teacher not found")
    
    subjects_assigned = db.query(models.Subject).filter(models.Subject.teacher_id == teacher_id).count()
    
    return {
        "teacher": teacher,
        "subjects_assigned": subjects_assigned,
        "department": teacher.department.name if teacher.department else "Not assigned"
    }