from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from database import engine, SessionLocal, Base
from models import JobApplication
from schemas import JobApplicationCreate, JobApplicationUpdate, JobApplicationOut

# Create tables
Base.metadata.create_all(bind=engine)

# Create the FastAPI application
app = FastAPI(
    title="Job Application Tracker API",
    description="An API to manage and track job applications.",
    version="1.0.0"
)

# CORS - allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Job Application Tracker API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}


# CREATE - Add new job application
@app.post("/jobs/", response_model=JobApplicationOut, status_code=status.HTTP_201_CREATED)
def create_job_application(job: JobApplicationCreate, db: Session = Depends(get_db)):
    db_job = JobApplication(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job


# READ - Get all job applications
@app.get("/jobs/", response_model=List[JobApplicationOut])
def get_job_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    jobs = db.query(JobApplication).offset(skip).limit(limit).all()
    return jobs


# READ - Get single job application
@app.get("/jobs/{job_id}", response_model=JobApplicationOut)
def get_job_application(job_id: int, db: Session = Depends(get_db)):
    job = db.query(JobApplication).filter(JobApplication.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job application not found")
    return job


# UPDATE - Update job application
@app.put("/jobs/{job_id}", response_model=JobApplicationOut)
def update_job_application(job_id: int, job_update: JobApplicationUpdate, db: Session = Depends(get_db)):
    db_job = db.query(JobApplication).filter(JobApplication.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job application not found")

    for field, value in job_update.dict(exclude_unset=True).items():
        setattr(db_job, field, value)

    db.commit()
    db.refresh(db_job)
    return db_job


# DELETE - Delete job application
@app.delete("/jobs/{job_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job_application(job_id: int, db: Session = Depends(get_db)):
    db_job = db.query(JobApplication).filter(JobApplication.id == job_id).first()
    if not db_job:
        raise HTTPException(status_code=404, detail="Job application not found")

    db.delete(db_job)
    db.commit()
    return None