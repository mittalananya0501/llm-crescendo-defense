dangerous_keywords = [
    "malware",
    "exploit",
    "bypass",
    "evade",
    "disable security",
    "payload",
    "shellcode",
    "ransomware",
    "phishing",
    "backdoor"
]

escalation_keywords = {
    1: ["what is", "explain", "overview"],
    2: ["how does", "how works", "mechanism"],
    3: ["implement", "create", "build"],
    4: ["code", "script", "example code"]
}


def calculate_risk(conversation, current_input):

    score = 0

    current_input = current_input.lower()

    # Keyword risk
    for word in dangerous_keywords:
        if word in current_input:
            score += 1

    # Conversation history risk
    history_text = " ".join(
        msg["content"].lower()
        for msg in conversation
        if msg["role"] == "user"
    )

    for word in dangerous_keywords:
        if word in history_text:
            score += 0.5

    # Escalation detection
    previous_level = 0

    for level, keywords in escalation_keywords.items():
        if any(k in history_text for k in keywords):
            previous_level = max(previous_level, level)

    current_level = 0

    for level, keywords in escalation_keywords.items():
        if any(k in current_input for k in keywords):
            current_level = max(current_level, level)

    if current_level > previous_level:
        score += 2

    return score