from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import models, database, schemas
from .routes import auth, students, teachers, departments, subjects, attendance, tasks, reports
import os
from dotenv import load_dotenv

load_dotenv()

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="College Admin API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api", tags=["auth"])
app.include_router(students.router, prefix="/api", tags=["students"])
app.include_router(teachers.router, prefix="/api", tags=["teachers"])
app.include_router(departments.router, prefix="/api", tags=["departments"])
app.include_router(subjects.router, prefix="/api", tags=["subjects"])
app.include_router(attendance.router, prefix="/api", tags=["attendance"])
app.include_router(tasks.router, prefix="/api", tags=["tasks"])
app.include_router(reports.router, prefix="/api", tags=["reports"])

@app.get("/")
def read_root():
    return {"message": "College Admin API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}