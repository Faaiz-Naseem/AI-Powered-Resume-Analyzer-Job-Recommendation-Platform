
import os
from dotenv import load_dotenv
from google import genai

from app.schemas.resume import ResumeAnalysis

# Load environment variables
load_dotenv()

# Get API key
API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing from your .env file")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def analyze_resume(resume):

    prompt = f"""
    Analyze the following resume and extract:

    - Full name
    - Email
    - Phone
    - Technical skills
    - Soft skills
    - Education
    - Projects
    - Experience
    - Certifications
    - Career interests

    Rules:
    1. Do not invent information.
    2. Extract only information present in the resume.
    3. Return empty strings or empty lists if information is missing.

    Resume:
    {resume}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": ResumeAnalysis
        }
    )

    result = ResumeAnalysis.model_validate_json(response.text) # type: ignore

    return result
