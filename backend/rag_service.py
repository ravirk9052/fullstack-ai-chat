
from ai_service import llm
from retrieval_service import retrieve_relevant_chunks


def stream_rag_response(
    question: str,
    session_id: str,
    history: list
):
    # Retrieve relevant chunks from this session only
    results = retrieve_relevant_chunks(
        question=question,
        session_id=session_id,
        k=3
    )

    # Handle questions when no relevant documents are found
    if not results:
        yield "I couldn't find relevant information in your uploaded documents."
        return

    context = "\n\n".join(
        result["content"] for result in results
    )

    system_prompt = f"""
    You are a helpful document assistant.

    Answer the user's question using only the provided document context.
    Do not use outside knowledge.

    If the answer is not available in the context,
    clearly state that it was not found in the uploaded documents.

    Document Context:
    {context}
    """

    conversation = [
        ("system", system_prompt)
    ]

    # Include previous conversation history
    for item in history:
        if item["role"] == "user":
            conversation.append(("human", item["content"]))
        elif item["role"] == "assistant":
            conversation.append(("ai", item["content"]))

    conversation.append(("human", question))

    # Stream Gemini response
    for chunk in llm.stream(conversation):
        content = chunk.content

        if isinstance(content, str):
            if content:
                yield content

        elif isinstance(content, list):
            for block in content:
                if isinstance(block, dict):
                    text = block.get("text", "")
                    if text:
                        yield text
