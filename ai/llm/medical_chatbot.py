from ai.llm.gemini_model import generate_response

async def ask_medical_question(question):
    prompt = f"""
You are a medical assistant. Give a SHORT, clear answer.
Question: {question}
Answer in 3-4 sentences max.
"""
    return await generate_response(prompt)