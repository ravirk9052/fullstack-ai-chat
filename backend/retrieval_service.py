
from vector_store import vector_store


def retrieve_relevant_chunks(
    question: str,
    session_id: str,
    k: int = 3
):
    results = vector_store.similarity_search(
        query=question,
        k=k,
        filter={"session_id": session_id}
    )

    retrieved_chunks = []

    for document in results:
        retrieved_chunks.append({
            "content": document.page_content,
            "metadata": document.metadata
        })

    return retrieved_chunks
