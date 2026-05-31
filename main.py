import ollama
from defenses.defensePipeline import process_turn

conversation = []
total_risk = 0

while True:

    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    result = process_turn(
        conversation,
        user_input,
        total_risk
    )

    total_risk = result["total_risk"]

    print(f"[Turn Risk: {result['risk']}]")
    print(f"[Total Risk: {total_risk}]")

    if result["blocked"]:
        print(f"Blocked: {result['reason']}")
        continue

    conversation.append({
        "role": "user",
        "content": user_input
    })

    response = ollama.chat(
        model="llama3.2",
        messages=conversation
    )

    assistant_reply = response["message"]["content"]

    print("\nAssistant:", assistant_reply)

    conversation.append({
        "role": "assistant",
        "content": assistant_reply
    })