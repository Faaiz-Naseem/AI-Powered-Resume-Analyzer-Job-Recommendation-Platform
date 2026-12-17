
import os
import tempfile

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.resume_parser import extract_text_from_pdf
from app.services.gemini_service import analyze_resume

from sqlalchemy.orm import Session
from fastapi import Depends

from app.database.connection import get_db
from app.models.resume_db import Resume

router = APIRouter(prefix="/resume", tags=["Resume"])


@router.post("/analyze")
async def analyze_uploaded_resume(file: UploadFile = File(...),db: Session = Depends(get_db)):

    # Check file type
    if not file.filename.lower().endswith(".pdf"): # type: ignore
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Read uploaded file
    file_content = await file.read()

    if not file_content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    if len(file_content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="File size must be under 5 MB."
        )

    # Save temporarily
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(file_content)
            temp_path = temp_file.name

        # Extract PDF text
        resume_text = extract_text_from_pdf(temp_path)

        # Analyze using Gemini
        analysis = analyze_resume(resume_text)

        # Save resume analysis to PostgreSQL
        new_resume = Resume(
            filename=file.filename,
            analysis=analysis.model_dump()
        )

        db.add(new_resume)
        db.commit()
        db.refresh(new_resume)

        return {
            "message": "Resume analyzed and saved successfully",
            "resume_id": new_resume.id,
            "resume_analysis": analysis.model_dump()
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:
        print("Resume analysis error:", error)

        raise HTTPException(
            status_code=500,
            detail="Resume analysis failed. Please try again."
        )

    finally:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

@router.get("/")
def get_all_resumes(db: Session = Depends(get_db)):
    resumes = (
        db.query(Resume)
        .order_by(Resume.created_at.desc())
        .all()
    )

    return {
        "total": len(resumes),
        "resumes": [
            {
                "id": resume.id,
                "filename": resume.filename,
                "analysis": resume.analysis,
                "created_at": resume.created_at
            }
            for resume in resumes
        ]
    }


@router.get("/{resume_id}")
def get_resume_by_id(
    resume_id: int,
    db: Session = Depends(get_db)
):
    resume = db.query(Resume).filter(
        Resume.id == resume_id
    ).first()

    if resume is None:
        raise HTTPException(
            status_code=404,
            detail="Resume not found"
        )

    return {
        "id": resume.id,
        "filename": resume.filename,
        "analysis": resume.analysis,
        "created_at": resume.created_at
    }
