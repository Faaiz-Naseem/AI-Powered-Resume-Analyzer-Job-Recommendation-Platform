import fitz  # PyMuPDF


def extract_text_from_pdf(file_path: str) -> str:

    extracted_text = []

    try:
        with fitz.open(file_path) as pdf:
            for page in pdf:
                page_text = page.get_text()
                extracted_text.append(page_text)

    except Exception as error:
        raise ValueError(f"Could not read PDF: {error}")

    # Combine text from all pages
    full_text = "\n".join(extracted_text)

    # Remove unnecessary whitespace
    cleaned_text = " ".join(full_text.split())

    if not cleaned_text:
        raise ValueError(
            "No readable text found. This may be a scanned PDF."
        )

    return cleaned_text
