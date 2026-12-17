
from langchain_chroma import Chroma
from embedding_service import embeddings
import uuid

# Create or load the vector database
vector_store = Chroma(
    collection_name="document_collection",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)


def store_document_chunks(
    chunks: list[str],
    document_name: str,
    session_id: str,
    document_id: str
):
    metadata = [
        {
            "source": document_name,
            "session_id": session_id,
            "document_id": document_id,
            "chunk_number": index + 1
        }
        for index in range(len(chunks))
    ]

    chunk_ids = [
        str(uuid.uuid4())
        for _ in chunks
    ]

    vector_store.add_texts(
        texts=chunks,
        metadatas=metadata,
        ids=chunk_ids
    )

    print(f"Successfully stored {len(chunks)} chunks!")
