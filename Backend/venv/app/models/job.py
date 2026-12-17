from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.database.connection import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String, nullable=False)
    company = Column(String, nullable=False)
    location = Column(String, nullable=True)

    description = Column(Text, nullable=False)
    required_skills = Column(Text, nullable=True)

    experience_level = Column(String, nullable=True)
    job_type = Column(String, nullable=True)

    application_url = Column(String, nullable=True)
    source = Column(String, nullable=True)

    Salary = Column(Integer,nullable=True)
    Benefits = Column(String,nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )