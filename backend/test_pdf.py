from pdf_service import extract_text_from_pdf

file_path = "sample.pdf"

text = extract_text_from_pdf(file_path)
print("Extracted PDF Text:")
print(text)