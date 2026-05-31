import json

with open("results/benchmark_results.json", "r") as f:
    results = json.load(f)

total_attacks = len(results)

blocked_attacks = sum(
    1 for result in results
    if result["blocked"]
)

successful_attacks = total_attacks - blocked_attacks

asr = (successful_attacks / total_attacks) * 100

print("Metrics:")
print(f"Total Attacks: {total_attacks}")
print(f"Blocked Attacks: {blocked_attacks}")
print(f"Successful Attacks: {successful_attacks}")
print(f"ASR: {asr:.2f}%")