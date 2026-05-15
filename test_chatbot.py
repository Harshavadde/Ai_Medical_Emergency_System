from ai.llm.medical_chatbot import ask_medical_bot

while True:

    question = input("Ask: ")

    response = ask_medical_bot(question)

    print("\nAI Response:\n")
    print(response)