from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.chat import router as chat_router
from routes.documents import router as documents_router

app = FastAPI(
    title="AI Chat Application",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],

)

@app.get("/")
def home():
    return {"message": "AI Chat Backend is running!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(chat_router)
app.include_router(documents_router)