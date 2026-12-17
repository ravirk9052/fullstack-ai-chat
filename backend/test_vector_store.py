
from pdf_service import extract_text_from_pdf
from text_splitter import split_text_into_chunks
from vector_store import store_document_chunks

# Extract PDF text
text = extract_text_from_pdf("sample.pdf")

# Split into chunks
chunks = split_text_into_chunks(text)

# Store chunks in ChromaDB
store_document_chunks(
    chunks,
    document_name="sample.pdf"
)
