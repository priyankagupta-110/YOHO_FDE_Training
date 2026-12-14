# Technical Proposal 1: Auto-Categorising Support Tickets
Prepared for: Client Support Operations | Final version

## Problem
Support agents manually tag every incoming ticket (~1,000/week), taking 30–60 seconds each (~10–15 agent-hours/week). This delays routing by hours and causes inconsistent reporting when agents disagree on labels. **Goal:** Assign each new ticket one category (e.g., Billing, Login/Access, Bug, Feature Request, Shipping) within seconds, with ≥60% of tickets needing no human tagging.

## Recommended Approach

| Approach | Strengths | Weaknesses | Verdict |
| :--- | :--- | :--- | :--- |
| **Keyword / Rules** | Quick (2–3 days), transparent | Brittle; misses paraphrases; rules decay | Baseline only |
| **Supervised Classifier** | Cheap, fast, consistent; learns client labels | Needs labelled history; weak on rare categories | **Core Engine** |
| **LLM Few-Shot** | No training data needed; handles new categories | Per-ticket cost, higher latency, output variance | Fallback only |

**Choice:** Hybrid pipeline. A lightweight supervised classifier (embeddings + logistic regression) handles standard tickets cheaply and consistently. Low-confidence tickets (expected 10–15%) route to an LLM prompted with category definitions; if still uncertain, they go to a human triage queue.

## Data Requirements
* 12–24 months of historical tickets (subject, body, final category): ≥5,000 tickets total and ≥100 per category.
* Written category taxonomy (name, definition, 2–3 examples per category; ≤12 categories) and PII masking rules (emails, phone numbers, card numbers).
* Stratified gold test set of 500 tickets labelled independently by two agents and held out from training.

## Evaluation Metric
* **Primary Target:** Macro F1 ≥ 0.85 on the gold set; overall accuracy ≥ 90%; recall ≥ 0.75 in every category.
* **Automation Target:** Coverage ≥ 60% of tickets auto-routed without human tagging at ≥ 95% precision.
* **Go/No-Go:** Must beat the rules baseline (expected macro F1 ~0.60) by ≥ 0.20. If macro F1 remains below 0.75 after tuning, deploy the rules baseline + human triage instead.

## Estimated Build Time
**16 working days (~4 weeks elapsed):** Data audit/cleaning (3d), rules baseline (1d), classifier training (4d), LLM fallback & thresholds (3d), evaluation (2d), helpdesk integration (2d), handover (1d), followed by a 2-week shadow run. Client provides data export, taxonomy by Day 3, API access, and ~1 day of agent time for gold labels.

## Key Trade-offs
* **Precision vs. Coverage:** Raising the confidence threshold ensures cleaner routing but sends more tickets to human agents.
* **Cost vs. Flexibility:** Classifier inference is near-free; LLM fallback on ~150 tickets/week costs under $5/month but adds ~1–2 seconds latency.
* **Risks:** Noisy historical labels cap accuracy, and new product bugs cause category drift—requiring monthly checks and quarterly retraining.

## Assumptions
* Tickets are in English, single-label (one category per ticket), and average ~1,000/week on an existing helpdesk with API access (e.g., Zendesk/Freshdesk).
* Historical labels are ≥90% accurate, categories remain stable at 8–12 classes, and cloud LLM usage is permitted once PII is masked.
