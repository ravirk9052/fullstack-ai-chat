
from langchain_huggingface import HuggingFaceEmbeddings


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


def generate_embeddings(text: str):
    return embeddings.embed_query(text)


def generate_document_embeddings(chunks: list[str]):
    return embeddings.embed_documents(chunks)
