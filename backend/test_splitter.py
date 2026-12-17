
from pdf_service import extract_text_from_pdf
from text_splitter import split_text_into_chunks

pdf_text = extract_text_from_pdf("sample.pdf")

chunks = split_text_into_chunks(pdf_text)

print("Total Chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\n--- Chunk {index} ---")
    print(chunk)
