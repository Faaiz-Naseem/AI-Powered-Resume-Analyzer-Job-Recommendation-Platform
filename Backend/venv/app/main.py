
from fastapi import FastAPI  # type: ignore[reportMissingImports]

app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered resume analysis and job recommendation platform",
    version="1.0.0"
)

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
