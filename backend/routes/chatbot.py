from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Request Model
class ChatRequest(BaseModel):
    question: str


@router.post("/medical-chat")
def medical_chat(req: ChatRequest):

    question = req.question.lower()

    # Fever
    if "fever" in question:

        response = """
• Drink plenty of fluids

• Take proper rest

• Use paracetamol if needed

• Monitor body temperature regularly

• Consult doctor if fever continues.
"""

    # Chest Pain
    elif "chest pain" in question:

        response = """
🚨 Chest Pain Emergency

• Stay calm

• Sit down and rest

• Call emergency services immediately

• Visit nearest hospital
"""

    # Accident
    elif "accident" in question:

        response = """
🚨 Accident First Aid

• Check injuries

• Stop bleeding

• Call ambulance

• Avoid moving patient unnecessarily
"""

    # Headache
    elif "headache" in question:

        response = """
• Drink water

• Reduce stress

• Take proper rest

• Avoid screen exposure
"""

    else:

        response = """
This question does not appear medical-related.
"""

    return {
        "response": response
    }