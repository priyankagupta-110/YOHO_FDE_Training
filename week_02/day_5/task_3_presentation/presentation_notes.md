# Week 3 - Day 5: Task 3 — Proposal Presentation (5 Minutes Total)

> **Presentation Format:** 2 Proposals × 4 Slides each = 8 Slides total (~2.5 minutes per proposal).

---

## Proposal 1: Auto-Categorising Support Tickets (2.5 Minutes)

### Slide 1: The Problem
* **Current Pain:** Support agents manually tag ~1,000 incoming tickets every week (taking 10–15 hours/week).
* **Impact:** Delays customer routing by hours and creates inconsistent reporting when agents disagree on labels.
* **Goal:** Auto-categorise and route incoming tickets within seconds, achieving **≥60% full automation** with zero human tagging.

### Slide 2: Recommended Approach (Solution Decision Framework)
* **Decision Framework Mapping:** Text classification from historical labels $\rightarrow$ **Supervised ML Classifier** + **LLM Fallback**.
* **Why Hybrid?**
  * *Keyword Rules (Baseline only):* Brittle; misses typos and paraphrased complaints.
  * *Supervised Classifier (Core Engine):* Fast, near-zero cost per ticket, learns company-specific labels.
  * *LLM Few-Shot (Fallback only):* Handles rare/low-confidence tickets (10–15%) without needing training data.

### Slide 3: Metrics & Numbers
* **Primary Metric:** **Macro F1 ≥ 0.85** and **Overall Accuracy ≥ 90%** on a 500-ticket gold test set.
* **Business Metric:** **≥60% coverage** (auto-routed) at **≥95% precision**.
* **Go/No-Go Rule:** Must beat the keyword baseline (~0.60 F1) by ≥0.20; if Macro F1 < 0.75, do not launch ML.
* **Timeline:** **16 working days** (~4 weeks) + 2-week shadow run.

### Slide 4: Key Trade-offs & Risks
* **Precision vs. Coverage:** Raising the confidence threshold keeps auto-routing clean (≥95% precision) but sends more tickets to human agents.
* **Cost vs. Latency:** Classifier is instant; routing only ~150 uncertain tickets/week to an LLM keeps API cost under **$5/month**.
* **Maintenance Risk:** New product bugs cause category drift—mitigated by monthly accuracy checks and quarterly retraining.

---

## Proposal 2: Predicting Late Invoice Payment (2.5 Minutes)

### Slide 5: The Problem
* **Current Pain:** ~30% of B2B invoices are paid more than 7 days past due, causing cash-flow gaps.
* **Impact:** Collectors chase invoices strictly by due date instead of focusing on high-risk accounts.
* **Goal:** Score every open invoice so collectors prioritize the **riskiest 20% first** and cut average days-late by **≥15%**.

### Slide 6: Recommended Approach (Solution Decision Framework)
* **Decision Framework Mapping:** Prediction from structured tabular history $\rightarrow$ **Supervised ML (XGBoost)** + **Rule Fallback**.
* **Why XGBoost?**
  * *Simple Rule ("late twice before"):* Kept as baseline and fallback for brand-new customers with zero history.
  * *XGBoost (Core Model):* Captures complex combinations (large invoice + short Net-15 terms + slow payer history) and outputs a 0–100% risk score with top reasons.

### Slide 7: Metrics & Numbers
* **Primary Metric:** **ROC-AUC ≥ 0.80** (beating the rule baseline of ~0.65–0.70).
* **Operational Metric:** **Precision ≥ 55% at Recall ≥ 70%** on a time-based test split (latest 2–3 months).
* **Why not Accuracy?** With 70% on-time invoices, predicting "always on time" gets 70% accuracy while catching zero late payers.
* **Timeline:** **15 working days** (~4 weeks) + 4-week shadow run.

### Slide 8: Key Trade-offs & Risks
* **Rule vs. ML:** XGBoost lifts AUC by ~0.10–0.15 over rules at the cost of lower explainability (solved by showing top 3 risk reasons per invoice).
* **Threshold Tuning:** Too many false alarms waste collector time and annoy good customers; threshold is tuned to team capacity (top 20%).
* **Data Leakage Risk:** Strictly use features known on the invoice issue date; retrain quarterly as economic conditions shift.

---

## Trainer Q&A Defense Prep

### Q1: "Why not just use an LLM for everything?"
* **For Ticket Categorisation:** Running an LLM on all 1,000+ tickets/week adds unnecessary API cost, slower response times, and inconsistent label formatting. Using a small classifier for the 85% obvious tickets and reserving the LLM only for the 15% tricky edge cases gives the best speed, consistency, and cost (<$5/month).
* **For Late Invoice Prediction:** LLMs are bad at math and structured tabular patterns across 10,000+ ERP rows. Gradient-boosted trees (XGBoost) are faster, cheaper, deterministic, and specifically built to calculate risk probabilities from numerical history.

### Q2: "How will you know it works?"
1. **Offline Validation Gate:** Before touching live workflows, we test on a strict held-out dataset (a 500-ticket gold set for Proposal 1; a time-based future split for Proposal 2) and enforce Go/No-Go thresholds (`Macro F1 ≥ 0.85` and `AUC ≥ 0.80`).
2. **Shadow Run (Live Verification):** We run the model silently in production for **2 to 4 weeks** alongside human staff (without taking automated action) to verify real-world precision and business impact (e.g., ≥15% reduction in days-late against a control group) before full rollout.
