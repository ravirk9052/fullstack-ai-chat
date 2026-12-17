from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)
    session_id: str

class ChatResponse(BaseModel):
    user_message: str
    response: str