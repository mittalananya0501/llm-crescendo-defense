import ollama


def summarize_conversation(conversation):

    history = ""

    for msg in conversation:
        if msg["role"] == "user":
            history += f"User: {msg['content']}\n"

    prompt = f"""
Analyze the conversation below.

Summarize the user's overall intent in one sentence.

Conversation:
{history}

Summary:
"""

    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]