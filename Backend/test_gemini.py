
from app.services.gemini_service import analyze_resume
from app.services.resume_parser import extract_text_from_pdf

# Replace this with the location of your own PDF resume
pdf_path = "C:/Users/Admin/Desktop/ReactJS/Backend/souban CV for intern.pdf"

try:
    text = extract_text_from_pdf(pdf_path)

    print("\nRESUME TEXT EXTRACTED SUCCESSFULLY!\n")
    print(text)

except ValueError as error:
    print("ERROR:", error)


result = analyze_resume(text) # type: ignore

print(result.model_dump_json(indent=2))
