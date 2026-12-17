from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
from models.chat import ChatRequest, ChatResponse
from ai_service import generate_ai_response, stream_ai_response
from database import get_conversation_history,save_message
from rag_service import stream_rag_response

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

@router.post("/", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    try:
        session_id = request.session_id
            # Retrieve previous conversation
        history = get_conversation_history(session_id)

        answer = generate_ai_response(request.message,history) 

         # Save current user message and AI response
        save_message(session_id, "user", request.message)
        save_message(session_id, "assistant", answer)

        return {
            "user_message": request.message,
            "response": answer
        }   
        
    except Exception as e:
        print("Gemini API Error:", e)

        raise HTTPException(
            status_code=502,
            detail="AI service is temporarily unavailable"
        )


@router.get("/history")
def get_chat_history(session_id: str):
    try:
        history = get_conversation_history(session_id)
        return {"session_id": session_id, "messages": history}

    except Exception as e:
        print("History Error:", e)
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve conversation history"
        )



@router.post("/stream")
def stream_chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    session_id = request.session_id

    def generate():
        history = get_conversation_history(session_id)
        full_response = ""

        # Save the current user message
        save_message(session_id, "user", request.message)

        try:
            for chunk in stream_ai_response(request.message, history):
                full_response += chunk
                yield chunk

            # Save complete AI response
            save_message(session_id, "assistant", full_response)

        except Exception as e:
            print("Streaming Error:", e)
            yield "\n[ERROR] Unable to generate response."

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )


@router.post("/rag/stream")
def stream_rag_chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    session_id = request.session_id

    def generate():
        history = get_conversation_history(session_id)
        full_response = ""

        save_message(session_id, "user", request.message)

        try:
            for chunk in stream_rag_response(
                question=request.message,
                session_id=session_id,
                history=history
            ):
                full_response += chunk
                yield chunk

            save_message(
                session_id,
                "assistant",
                full_response
            )

        except Exception as e:
            print("RAG Streaming Error:", e)
            yield "\n[ERROR] Unable to generate RAG response."

    return StreamingResponse(
        generate(),
        media_type="text/plain"
    )
