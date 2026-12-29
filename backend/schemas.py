from pydantic import BaseModel, HttpUrl, validator
from datetime import datetime
from typing import Optional


class JobApplicationBase(BaseModel):
    company_name: str
    position: str
    location: Optional[str] = None
    application_date: Optional[datetime] = None
    status: Optional[str] = "Applied"
    notes: Optional[str] = None
    link: Optional[str] = None


class JobApplicationCreate(JobApplicationBase):
    pass


class JobApplicationUpdate(BaseModel):
    company_name: Optional[str] = None
    position: Optional[str] = None
    location: Optional[str] = None
    application_date: Optional[datetime] = None
    status: Optional[str] = None
    notes: Optional[str] = None
    link: Optional[str] = None


class JobApplicationOut(JobApplicationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True