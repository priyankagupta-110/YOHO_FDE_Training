# Week 3 - Day 3: Task 1 - Decision Template Practice

## 1. Solution Decision Framework Mapping
* **Calculation** -> Python function
* **Exact lookup** -> SQL
* **Fixed rule** -> `if/else`
* **Prediction from history** -> ML
* **Answer from documents** -> RAG + LLM
* **Multi-step process** -> Agent

## 2. Filled Decision Template (8 Problems)

| Problem | Input | Output | Constraints (Latency, Cost, Explainability) | Recommended Tool | Human Approval Needed? | Why |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Leave balance lookup** | Employee ID + Leave type (Structured) | Exact remaining leave days (Number) | **Latency:** <100 ms; **Cost:** Near zero; **Explainability:** 100% exact | **SQL** | No | Direct primary-key database lookup (`WHERE emp_id = ...`); fast, free, and 100% deterministic. |
| **2. Invoice tax calculation** | Base invoice amount + GST rate % (Structured) | Exact tax & total payable amount | **Latency:** <10 ms; **Cost:** Zero; **Explainability:** 100% auditable | **Python function** | No | Follows a strict mathematical formula (`amount * tax_rate`) with zero room for approximation. |
| **3. Resume screening** | Candidate resume PDF + Job description (Unstructured) | Fit score & shortlist/reject tag | **Latency:** Few seconds; **Cost:** Low-Medium; **Explainability:** High (must prevent hiring bias) | **RAG + LLM** *(or Hybrid Rules + ML)* | **Yes (Mandatory)** | Compares unstructured resume text against job criteria; human review is required to avoid bias and false rejections. |
| **4. HR policy Q&A** | Employee question + HR Policy PDFs (Unstructured) | Grounded answer with policy citation | **Latency:** 1-3 seconds; **Cost:** Low; **Explainability:** Must cite exact policy clause | **RAG + LLM** | No *(unless sensitive/legal)* | Retrieves matching sections from updated HR PDFs and generates a grounded answer without retraining. |
| **5. Predicting attrition** | Historical HR records (tenure, hikes, ratings, leaves) | Churn risk probability (`0.0` - `1.0`) | **Latency:** Batch (monthly); **Cost:** Low; **Explainability:** Medium (feature importance) | **ML (Classification)** | **Yes (HR Partner)** | Learns multi-factor patterns from historical tabular records where no single fixed rule works. |
| **6. Auto-reply to emails** | Incoming customer email + FAQ/KB docs | Drafted email reply | **Latency:** Seconds-Minutes; **Cost:** Low; **Explainability:** Moderate | **RAG + LLM** | **Yes (for escalations)** | Understands free-text customer messages and drafts polite responses using approved company knowledge. |
| **7. Monthly payroll run** | Attendance logs, salary structure, tax slabs, deductions | Payslips & bank payout file | **Latency:** Batch (minutes); **Cost:** Near zero; **Explainability:** 100% legally auditable | **Python function + SQL (`if/else`)** | **Yes (Finance Sign-off)** | Governed by strict statutory formulas and rules; any probabilistic error causes serious financial/legal risk. |
| **8. Onboarding workflow across 4 systems** | New hire profile (HRMS, Email, Slack, GitHub/Jira APIs) | Provisioned accounts & welcome kit | **Latency:** Minutes; **Cost:** Medium; **Explainability:** Step-by-step audit log | **Agent** | **Yes (IT/Manager check)** | Coordinates multi-step tool/API calls across 4 separate systems and handles exceptions dynamically. |

## 3. Top 2 Problems Most Often Wrongly Solved with an LLM
1. **Invoice tax calculation:** Teams often send invoice text to an LLM to compute GST and totals, but LLMs predict text probabilistically and make math mistakes—a **Python function** is 100% exact, instant, and free.
2. **Leave balance lookup (and Monthly payroll run):** Using an LLM to fetch exact employee balances wastes API tokens, adds latency, and risks hallucinating numbers when a simple **SQL query** solves it in milliseconds.
