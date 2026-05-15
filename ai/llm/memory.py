conversation_memory = []


def add_to_memory(role, content):

    conversation_memory.append({
        "role": role,
        "content": content
    })

    if len(conversation_memory) > 10:
        conversation_memory.pop(0)


def get_memory_context():

    memory_text = ""

    for item in conversation_memory:

        memory_text += (
            f"{item['role']}: {item['content']}\n"
        )

    return memory_text