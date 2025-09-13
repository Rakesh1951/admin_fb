from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from .. import models, schemas, database
from .auth import get_current_admin

router = APIRouter()

@router.get("/tasks", response_model=List[schemas.Task])
def get_tasks(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    tasks = db.query(models.Task).offset(skip).limit(limit).all()
    return tasks

@router.post("/tasks", response_model=schemas.Task)
def create_task(task: schemas.TaskCreate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    db_task = models.Task(**task.dict())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@router.get("/tasks/{task_id}", response_model=schemas.Task)
def get_task(task_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/tasks/{task_id}", response_model=schemas.Task)
def update_task(task_id: int, task_update: schemas.TaskUpdate, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    update_data = task_update.dict(exclude_unset=True)
    
    # If status is being changed to completed, set completed_at timestamp
    if 'status' in update_data and update_data['status'] == models.TaskStatus.COMPLETED and task.status != models.TaskStatus.COMPLETED:
        update_data['completed_at'] = datetime.utcnow()
    
    for key, value in update_data.items():
        setattr(task, key, value)
    
    db.commit()
    db.refresh(task)
    return task

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    task = db.query(models.Task).filter(models.Task.id == task_id).first()
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    db.delete(task)
    db.commit()
    return {"message": "Task deleted successfully"}

@router.get("/tasks/status/{status}", response_model=List[schemas.Task])
def get_tasks_by_status(status: models.TaskStatus, db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    tasks = db.query(models.Task).filter(models.Task.status == status).all()
    return tasks

@router.get("/tasks/pending/count")
def get_pending_tasks_count(db: Session = Depends(database.get_db), current_admin: models.Admin = Depends(get_current_admin)):
    count = db.query(models.Task).filter(models.Task.status == models.TaskStatus.PENDING).count()
    return {"count": count}