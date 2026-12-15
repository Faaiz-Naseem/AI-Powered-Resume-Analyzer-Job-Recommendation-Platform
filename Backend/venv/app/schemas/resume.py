
from pydantic import BaseModel


class ResumeAnalysis(BaseModel):
    full_name: str = ""
    email: str = ""
    phone: str = ""

    technical_skills: list[str] = []
    soft_skills: list[str] = []

    education: list[str] = []
    projects: list[str] = []
    experience: list[str] = []

    certifications: list[str] = []
    career_interests: list[str] = []
