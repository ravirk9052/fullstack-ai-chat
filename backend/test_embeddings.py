
from pdf_service import extract_text_from_pdf
from text_splitter import split_text_into_chunks
from embedding_service import generate_document_embeddings

text = extract_text_from_pdf("sample.pdf")

chunks = split_text_into_chunks(text)

vectors = generate_document_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(vectors))
# print("Vector dimensions:", len(vectors[0]))

# print("\nFirst embedding:")
# print(vectors[0])

query = "What is React?"

# query_vector = embeddings.embed_query(query)

# print("Query dimensions:", len(query_vector))
