from fastapi import APIRouter
from pydantic import BaseModel

from ai.llm.medical_chatbot import (
    ask_medical_question
)

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/medical-chat")
def medical_chat(req: ChatRequest):

    response = ask_medical_question(
        req.question
    )

    return {
        "response": response
    }