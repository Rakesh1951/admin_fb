from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime, date
from .models import TaskStatus

# Auth schemas
class AdminLogin(BaseModel):
    email: EmailStr
    password: str

class AdminCreate(BaseModel):
    email: EmailStr
    password: str
    full_name: str

class AdminResponse(BaseModel):
    id: int
    email: str
    full_name: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

# Department schemas
class DepartmentBase(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    head_of_department: Optional[str] = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    head_of_department: Optional[str] = None

class Department(DepartmentBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Subject schemas
class SubjectBase(BaseModel):
    name: str
    code: str
    credits: Optional[int] = 3
    department_id: int
    teacher_id: Optional[int] = None

class SubjectCreate(SubjectBase):
    pass

class SubjectUpdate(BaseModel):
    name: Optional[str] = None
    code: Optional[str] = None
    credits: Optional[int] = None
    department_id: Optional[int] = None
    teacher_id: Optional[int] = None

class Subject(SubjectBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Teacher schemas
class TeacherBase(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    department_id: int
    qualification: Optional[str] = None
    experience_years: Optional[int] = None

class TeacherCreate(TeacherBase):
    pass

class TeacherUpdate(BaseModel):
    employee_id: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department_id: Optional[int] = None
    qualification: Optional[str] = None
    experience_years: Optional[int] = None
    is_active: Optional[bool] = None

class Teacher(TeacherBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Student schemas
class StudentBase(BaseModel):
    student_id: str
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    department_id: int
    semester: Optional[int] = None
    year_of_admission: Optional[int] = None

class StudentCreate(StudentBase):
    pass

class StudentUpdate(BaseModel):
    student_id: Optional[str] = None
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    department_id: Optional[int] = None
    semester: Optional[int] = None
    year_of_admission: Optional[int] = None
    is_active: Optional[bool] = None

class Student(StudentBase):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Attendance schemas
class AttendanceBase(BaseModel):
    student_id: int
    subject_id: int
    date: date
    is_present: bool
    remarks: Optional[str] = None

class AttendanceCreate(AttendanceBase):
    pass

class AttendanceUpdate(BaseModel):
    is_present: Optional[bool] = None
    remarks: Optional[str] = None

class Attendance(AttendanceBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Task schemas
class TaskBase(BaseModel):
    title: str
    description: Optional[str] = None
    status: TaskStatus = TaskStatus.PENDING
    priority: str = "medium"
    assigned_to: Optional[str] = None
    due_date: Optional[date] = None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None
    priority: Optional[str] = None
    assigned_to: Optional[str] = None
    due_date: Optional[date] = None

class Task(TaskBase):
    id: int
    created_at: datetime
    completed_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# Dashboard schemas
class DashboardStats(BaseModel):
    total_students: int
    total_teachers: int
    total_departments: int
    total_subjects: int
    today_attendance_percentage: float
    pending_tasks: int
    upcoming_classes: int

class AttendanceTrend(BaseModel):
    date: str
    percentage: float

class SubjectPerformance(BaseModel):
    subject_name: str
    attendance_percentage: float