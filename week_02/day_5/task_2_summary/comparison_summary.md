# Week 3 - Day 5: Comparison Summary (All 5 Proposals)

## 1. Summary Comparison Table

| Scenario | Approach | Data Needed | Metric | Build Time | Biggest Risk | Business Value (Bonus) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Support Ticket Routing** | Classifier + LLM Fallback | 5,000 labelled tickets | Macro F1 ≥ 0.85 | 16 days | Noisy historical labels | **High** |
| **2. Late Invoice Prediction** | XGBoost + Rule Fallback | 10,000 invoices (12+ mos) | AUC ≥ 0.80, Recall ≥ 70% | 15 days | Customer behaviour shifts | **High** |
| **3. HR Policy Q&A** | RAG + LLM | 60+ pages HR PDFs + 100 Q&As | Faithfulness ≥ 0.95 | 12 days | Hallucinating wrong policy | **Medium** |
| **4. Personalised Email Drafts** | LLM + Structured Prompt | CRM fields + 20 sample emails | Human Rating ≥ 4/5, Edit ≤ 25% | 10 days | Inventing false CRM facts | **Medium** |
| **5. Duplicate Customer Records** | Layered SQL + `rapidfuzz` + Embeddings | 50k CRM rows + 500 labelled pairs | Precision ≥ 0.95, Recall ≥ 0.85 | 14 days | Merging two different customers | **High** |

---

## 2. Ranking: Easiest to Hardest to Deliver (5-Line Justification)
1. **Easiest — 4. Personalised Email Drafts (10 days):** Needs no model training—only prompt engineering with 20 sample emails and a CRM UI button.
2. **Second — 3. HR Policy Q&A (12 days):** Standard RAG setup on existing PDFs; main work is clean chunking and role-based access filtering.
3. **Third — 5. Duplicate Customer Records (14 days):** Runs as a weekly batch script using SQL and `rapidfuzz`, avoiding complex real-time API deployment.
4. **Fourth — 2. Late Invoice Prediction (15 days):** Requires careful tabular feature engineering and strict time-based splits to prevent data leakage.
5. **Hardest — 1. Support Ticket Routing (16 days):** Combines two models (classifier + LLM fallback), live helpdesk webhook integration, and noisy label cleanup.

---

## 3. Human-in-the-Loop (HITL) Requirements
* **4. Personalised Email Drafts (Mandatory):** Sales reps must review and click "Send" on every draft so wrong facts or awkward phrasing never reach a client.
* **5. Duplicate Customer Records (Borderline Queue):** Pairs with 80–94% similarity go to a data steward for approval because accidentally merging two different customers corrupts billing.
* **1. Support Ticket Routing (Low-Confidence Queue):** Tickets below the classifier/LLM confidence threshold route to human triage so urgent customer bugs aren't misrouted.
* **3. HR Policy Q&A (Sensitive Escalation):** Questions involving resignation, medical leave, or disciplinary issues bypass the bot and escalate to an HR partner.
* **2. Late Invoice Prediction (Action Decision):** Collectors review the top 20% risk scores and top risk reasons before calling clients, avoiding unnecessary pressure on loyal payers.

---

## 4. Bonus Challenge: Which Scenario to Build First?
I would build **Scenario 2 (Late Invoice Prediction)** first. It delivers **High business value** by directly accelerating cash flow, uses **clean structured ERP data** that already exists without manual labelling, and launches safely as a weekly risk report with zero disruption to live customer-facing systems.

