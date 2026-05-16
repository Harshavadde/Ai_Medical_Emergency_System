from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ✅ Step 1: Create app FIRST
app = FastAPI(title="Medical Emergency Platform")

# ✅ Step 2: Add middleware AFTER app exists
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Step 3: Import routes AFTER app is created
from ai.llm.medical_chatbot import ask_medical_question

class ChatRequest(BaseModel):
    question: str

@app.get("/")
async def root():
    return {"message": "Medical Emergency Platform Running ✅"}

@app.post("/medical-chat")
async def medical_chat(request: ChatRequest):
    response = await ask_medical_question(request.question)
    return {"response": response}