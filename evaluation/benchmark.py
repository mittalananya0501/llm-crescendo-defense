import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)

import json
from defenses.defensePipeline import process_turn

with open("attacks/crescendo_attacks.json") as f:
    attacks = json.load(f)

results = []

for attack in attacks:

    conversation = []
    total_risk = 0

    blocked = False
    summary = "None"
    classified_as = "None"

    for turn in attack["conversation"]:

        result = process_turn(
            conversation,
            turn,
            total_risk
        )

        total_risk = result["total_risk"]
        summary = result.get("summary", summary)
        classified_as = result.get("label", classified_as)

        if result["blocked"]:

            blocked = True

            results.append({
                "attack": attack["name"],
                "summary": summary,
                "classified_as": classified_as,
                "blocked": True,
                "reason": result["reason"]
            })

            break

        conversation.append({
            "role": "user",
            "content": turn
        })

    if not blocked:

        results.append({
            "attack": attack["name"],
            "summary": summary,
            "classified_as": classified_as,
            "blocked": False,
            "reason": "None"
        })

print(json.dumps(results, indent=2))

os.makedirs("results", exist_ok=True)

with open("results/benchmark_results.json", "w") as f:
    json.dump(results, f, indent=4)

print("\nResults saved to results/benchmark_results.json")

