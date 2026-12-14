# Week 3 - Day 5: Task 4 — Peer Review Form & Bonus Challenge

> **Checklist Used:** Problem clear | Approach justified | Data needs realistic | Metric measurable | Build time realistic | Trade-offs honest | Fits on 1 page | Assumptions included.

---

## 1. Peer Proposal 1 Review: Auto-Categorising Support Tickets

### 3 Strengths
1. **Strong Hybrid Justification:** Clearly compares Keyword Rules, Supervised Classifier, and Few-Shot LLM in a table, explaining why using a classifier for 85–90% of tickets and an LLM only as a low-confidence fallback optimizes both cost and latency.
2. **Well-Defined Numeric Metrics & Go/No-Go Gate:** Sets concrete targets (`Macro F1 ≥ 0.85`, `≥60%` auto-routing at `≥95%` precision) and includes a realistic Go/No-Go rule (fall back to rules + human triage if F1 < 0.75).
3. **Complete One-Page Structure:** Fits cleanly on a single page with a day-by-day build breakdown (16 working days), PII masking policy, and explicit assumptions at the bottom.

### 3 Improvement Points
1. **Confidence Threshold Tuning Details:** Specify how the confidence threshold separating the classifier, LLM fallback, and human queue will be chosen (e.g., tuned on a validation set to guarantee ≥95% precision).
2. **Multi-Label Edge Cases:** While single-label tickets are listed under Assumptions, briefly mention what happens if a customer writes about two issues in one ticket (e.g., Billing + Bug—route to primary category or human queue).
3. **Cost Sensitivity Note:** Explicitly note the LLM token cap or prompt length limit so the `<$5/month` estimate holds even if customers paste long error logs.

---

## 2. Peer Proposal 2 Review: Predicting Late Invoice Payment

### 3 Strengths
1. **Leakage Prevention & Time-Based Split:** Explicitly restricts features to data known *at the invoice issue date* and evaluates on a chronological hold-out (latest 2–3 months) rather than a random split.
2. **Clear Explanation of Class Imbalance:** Explains in plain language why 70% accuracy is misleading when 30% of invoices are late, justifying `ROC-AUC ≥ 0.80` and `Precision ≥ 55% at Recall ≥ 70%`.
3. **Actionable Fallback & Explainability:** Keeps a simple rule as fallback for brand-new customers with no history and outputs top risk reasons per invoice so collectors trust the score.

### 3 Improvement Points
1. **Shadow Run Control Group Sizing:** Clarify how the hold-out customer group during the 4-week shadow run will be balanced (e.g., stratified by invoice volume and customer size) to accurately measure the `≥15%` reduction in days-late.
2. **Partial Payment Handling:** Data quality checks mention confirming how partial payments are handled, so define the exact rule (e.g., an invoice counts as "paid" only when ≥95% of the balance is settled).
3. **Cold-Start Transition Rule:** Define the exact threshold when a new customer moves from the rule fallback to the XGBoost model (e.g., once they have ≥3 completed historical invoices).

---

## 3. Feedback Applied to My Own 5 Proposals
Based on peer review feedback collected during the session, I updated my final 5 proposals in `task_1_proposals/`:
* **Added Explicit Go/No-Go Rules:** Ensured every proposal states what happens if the offline test metric fails (e.g., shipping rules or restricting RAG to direct PDF quotes).
* **Clarified Human-in-the-Loop Escalation:** Specified exact score cutoffs (such as 80–94% similarity in Proposal 5) and sensitive topic triggers (resignation/medical queries in Proposal 3).
* **Tightened Formatting:** Trimmed wordy bullets so all 5 final proposals fit cleanly onto **1 page each**.

---

## 4. Bonus Challenge: Best Peer Proposal & Justification

* **Selected Best Proposal:** **Technical Proposal 2 — Predicting Late Invoice Payment**
* **Why It Is the Strongest:**
  1. **Direct Business Alignment:** Ties model output directly to team capacity—collectors can only chase ~20% of open invoices, so the model ranks the riskiest 20% and targets a measurable business outcome (`≥15%` fewer days-late).
  2. **Rigorous ML Engineering:** Prevents common real-world failures before coding starts by enforcing a Days 1–3 data quality gate, guarding against target leakage, and using a time-based validation split.
  3. **Practical Explainability & Fallback:** Balances accuracy and trust by pairing XGBoost with top risk reasons for existing clients and a transparent rule fallback for new clients.

