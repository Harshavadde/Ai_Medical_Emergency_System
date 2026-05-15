import ollama

from ai.llm.rag_pipeline import retrieve_context
from ai.llm.prompt_templates import MEDICAL_PROMPT
from ai.llm.memory import (
    add_to_memory,
    get_memory_context
)

MEDICAL_KEYWORDS = [

    "fever",
    "headache",
    "burn",
    "pain",
    "doctor",
    "hospital",
    "medicine",
    "injury",
    "blood",
    "fracture",
    "stroke",
    "heart",
    "diabetes",
    "cough",
    "cold",
    "infection",
    "rash",
    "vomit",
    "nausea",
    "breathing",
    "asthma",
    "emergency",
    "medical",
    "treatment",
    "symptom",
    "disease"
]


def is_medical_query(question):

    question = question.lower()

    for keyword in MEDICAL_KEYWORDS:

        if keyword in question:
            return True

    return False


def ask_medical_bot(question):

    if not is_medical_query(question):

        return (
            "This question does not appear "
            "to be medical-related."
        )

    context = retrieve_context(question)

    combined_context = "\n".join(context[:1])

    combined_context = combined_context[:800]

    memory_context = get_memory_context()

    prompt = MEDICAL_PROMPT.format(
        memory=memory_context,
        context=combined_context,
        question=question
    )

    response = ollama.chat(
        model='tinyllama',
        messages=[
            {
                'role': 'system',
                'content': (
                    'You are a concise medical assistant.'
                )
            },
            {
                'role': 'user',
                'content': prompt
            }
        ]
    )

    answer = response['message']['content']

    add_to_memory("user", question)
    add_to_memory("assistant", answer)

    return answer.strip()