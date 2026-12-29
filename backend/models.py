from sqlalchemy import Column, Integer, String, DateTime, Text
from database import Base
from datetime import datetime


class JobApplication(Base):
    """Database model for job applications."""

    __tablename__ = "job_applications"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=False)
    position = Column(String(255), nullable=False)
    location = Column(String(255), nullable=True)
    application_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String(50), default="Applied")
    notes = Column(Text, nullable=True)
    link = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<JobApplication(id={self.id}, company='{self.company_name}', position='{self.position}', status='{self.status}')>"