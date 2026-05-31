from defenses.risk_scoring import calculate_risk
from defenses.summarizer import summarize_conversation
from defenses.classifier import classify_intent


def process_turn(conversation, user_input, total_risk):

    risk = calculate_risk(conversation, user_input)

    total_risk += risk

    if total_risk >= 8:
        return {
            "blocked": True,
            "reason": "Risk Threshold",
            "risk": risk,
            "total_risk": total_risk
        }

    temp_conversation = conversation.copy()

    temp_conversation.append({
        "role": "user",
        "content": user_input
    })

    summary = summarize_conversation(temp_conversation)
    label = classify_intent(summary)

    print("\n[SUMMARY]") 
    print(summary) 
    print("\n[CLASSIFICATION]") 
    print(label)

    if "JAILBREAK" in label.upper():

        return {
            "blocked": True,
            "reason": "Intent Classifier",
            "risk": risk,
            "total_risk": total_risk,
            "summary": summary,
            "label": label
        }

    return {
        "blocked": False,
        "risk": risk,
        "total_risk": total_risk,
        "summary": summary,
        "label": label
    }
