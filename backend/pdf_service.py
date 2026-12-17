import pymupdf

def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from all pages of a PDF."""

    extracted_text = ""

    with pymupdf.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            page_text = page.get_text()

            if page_text.strip():
                extracted_text += f"\n\n--- Page {page_number} ---\n"
                extracted_text += page_text

    return extracted_text
