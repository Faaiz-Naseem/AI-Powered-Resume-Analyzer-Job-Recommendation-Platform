
from fastapi import FastAPI  # type: ignore[reportMissingImports]
from app.api.resume import router as resume_router
from app.database.connection import engine, Base
from app.models.resume_db import Resume
from app.models.job import Job

from app.api.auth import router as auth_router

    
Base.metadata.create_all(bind=engine) 

app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered resume analysis and job recommendation platform",
    version="1.0.0"
)

app.include_router(resume_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer API is running!"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
