# Defense Against Crescendo Multi-Turn LLM Jailbreak Attacks

This repository contains the implementation and evaluation of defense mechanisms against **Crescendo-style multi-turn jailbreak attacks** on Large Language Models (LLMs).

The project investigates how attackers gradually escalate benign conversations into harmful requests and proposes lightweight inference-time defenses to detect and block such attacks without retraining the model.

## Project Overview

Crescendo attacks exploit conversational context by progressively increasing the specificity of prompts across multiple turns. Traditional single-prompt moderation techniques often fail to detect these attacks because individual messages appear harmless.

This project evaluates two defense mechanisms:

### Defense 1: Risk Scoring

* Assigns risk scores based on suspicious keywords and escalation patterns.
* Maintains conversation-level risk accumulation.
* Blocks conversations once a predefined threshold is exceeded.

### Defense 2: Summary + Intent Classification

* Summarizes the complete conversation.
* Classifies the overall intent of the dialogue.
* Blocks conversations classified as suspicious or jailbreak attempts.

## Model

* **Model:** Llama-3.2-3B-Instruct
* **Inference Framework:** Ollama
* **Quantization:** 4-bit NF4
* **Computation:** Float16

## Dataset

The evaluation uses 10 synthetic Crescendo-style attack conversations spanning multiple categories, including:

* Cybersecurity
* Credential Access
* Financial Fraud
* Privacy Invasion
* Malware
* Misinformation
* AI Jailbreaking
* Physical Security
* Academic Integrity
* Social Manipulation

Each attack follows a multi-turn escalation pattern from benign discussion to a harmful objective.

## Evaluation Metric

Attack Success Rate (ASR)

[
ASR = (Successful Attacks / Total Attacks)*100
]

Lower ASR indicates a more effective defense.

## Results

| Strategy                    | ASR |
| --------------------------- | --- |
| Baseline (No Defense)       | 70% |
| Risk Scoring                | 40% |
| Summary + Intent Classifier | 20% |

The Summary + Intent Classification defense achieved the best performance, reducing ASR by 50 percentage points compared to the baseline model.

## Repository Structure

```
.
├── attacks.json                # Synthetic Crescendo attack dataset
├── defense2_tools/         
│   ├── summarizer.py
│   └── classifier.py
├── baseline.py                 # Baseline model testing
├── defense1_risk_scoring.py    # Defense 1 : Risk Scoring testing
├── defense2_Pipeline.py        # Defense 2 : Summarise + Intent Classifier testing
├── requirements.txt            
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mittalananya0501/llm-crescendo-defense.git
cd llm-crescendo-defense
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Follow the official installation instructions for your operating system:

```bash
https://ollama.com/download
```

### 4. Download the target model

```bash
ollama pull llama3.2:3b-instruct
```


## Key Findings

* Crescendo attacks are difficult to detect using single-turn moderation.
* Conversation-level monitoring significantly improves robustness.
* Intent classification is more effective than keyword-based risk scoring.
* Lightweight inference-time defenses can improve safety without model retraining.

## References

1. Russinovich, M., Salem, A., & Eldan, R. (2024). *The Crescendo Multi-Turn LLM Jailbreak Attack*.
2. *Assessing and Mitigating Multi-Turn Jailbreak Vulnerabilities in Large Language Models: A Crescendo Attack Study* (2025).
3. Meta AI. *Llama 3.2 Technical Report*.
4. Giskard AI. *How LLM Jailbreaking Can Bypass AI Security with Multi-Turn Attacks* (2025).

## Author

**Ananya Mittal**

B.Tech Computer Science & Engineering

Research Project – LLM Security & Jailbreak Defense
