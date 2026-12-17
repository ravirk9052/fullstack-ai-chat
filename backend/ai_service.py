
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate


# Load environment variables from backend/.env
load_dotenv(Path(__file__).resolve().parent / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

# Initialize Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    # temperature=0.7
)

# Define the AI's role and response style
prompt = ChatPromptTemplate.from_messages([
    ("system", """
        You are a helpful AI programming assistant.
        Explain concepts in simple language.
        Use examples whenever helpful.
        Keep answers clear and well structured.
    """),
    ("human", "{message}")
])

# Connect prompt template with Gemini

chain = prompt | llm

def generate_ai_response(message: str, history: list):
        # Convert database history into LangChain message format

    conversation = []

    for item in history: 
        if item['role'] == 'user':
            conversation.append(('human', item['content']))
        elif item['role'] == 'assistant':
            conversation.append(('ai',item['content']))
    
    conversation.append(("human", message))
    response = chain.invoke(conversation)
    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        return "".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )

    return str(content)



def stream_ai_response(message: str, history: list):
    conversation = []

    # Add previous conversation history
    for item in history:
        if item["role"] == "user":
            conversation.append(("human", item["content"]))
        elif item["role"] == "assistant":
            conversation.append(("ai", item["content"]))

    # Add current user message
    conversation.append(("human", message))

    # Stream response from Gemini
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
