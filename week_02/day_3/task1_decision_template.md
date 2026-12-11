# Week 3 - Day 3: Task 1 - Decision Template Practice

## Solution Decision Framework Mapping
* **Calculation** -> Python function
* **Exact lookup** -> SQL
* **Fixed rule** -> `if/else`
* **Prediction from history** -> ML
* **Answer from documents** -> RAG + LLM
* **Multi-step process** -> Agent

## Filled Decision Template

| Problem | Input | Output | Constraints | Recommended tool | Why |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Leave balance lookup** | Employee ID + Leave type (Structured) | Remaining leave days (Exact number) | **Latency:** <100 ms<br>**Cost:** Near zero<br>**Explainability:** 100% exact<br>**Human Approval:** No | **SQL** | Direct primary-key lookup (`WHERE emp_id = ...`); deterministic, instant, and zero cost. |
| **2. Invoice tax calculation** *(Highlighted: Often wrongly solved with LLM)* | Base invoice amount + GST slab % (Structured) | Exact tax amount & total payable | **Latency:** <10 ms<br>**Cost:** Zero<br>**Explainability:** 100% auditable<br>**Human Approval:** No | **Python function** | Follows an exact mathematical formula (`amount * tax_rate`) with zero room for approximation. |
| **3. Resume screening** | Candidate PDF/DOCX + Job description (Unstructured) | Fit score & shortlist/reject status | **Latency:** Few seconds<br>**Cost:** Low-Medium<br>**Explainability:** High (bias check required)<br>**Human Approval:** **Yes (Mandatory)** | **RAG + LLM** *(or Hybrid Rules + ML)* | Evaluates unstructured resume text against job criteria; human approval is mandatory to prevent hiring bias. |
| **4. HR policy Q&A** | Employee question + HR Policy PDFs (Unstructured) | Grounded answer with policy citation | **Latency:** 1-3 seconds<br>**Cost:** Low<br>**Explainability:** Must cite exact clause<br>**Human Approval:** No *(unless sensitive/legal)* | **RAG + LLM** | Retrieves relevant sections from policy PDFs and generates a grounded answer without retraining. |
| **5. Predicting attrition** | Historical HR records (tenure, salary hikes, ratings, leaves) | Churn probability score (`0.0` - `1.0`) | **Latency:** Batch (monthly)<br>**Cost:** Low<br>**Explainability:** Medium (feature importance)<br>**Human Approval:** **Yes (HR Partner)** | **ML** | Learns complex non-linear patterns from historical tabular records where no single fixed rule works. |
| **6. Auto-reply to emails** | Incoming customer email + FAQ/KB docs | Drafted email response | **Latency:** Seconds-Minutes<br>**Cost:** Low<br>**Explainability:** Moderate<br>**Human Approval:** **Yes (for escalations)** | **RAG + LLM** | Understands free-text customer queries and drafts polite responses using approved company knowledge. |
| **7. Monthly payroll run** *(Highlighted: Often wrongly solved with LLM)* | Attendance logs, salary structure, tax slabs, deductions | Payslips & bank payout batch file | **Latency:** Batch (minutes)<br>**Cost:** Near zero<br>**Explainability:** 100% legally auditable<br>**Human Approval:** **Yes (Finance Sign-off)** | **Python function + SQL (`if/else`)** | Governed by strict statutory formulas and rules; any probabilistic error causes severe financial/legal risk. |
| **8. Onboarding workflow across 4 systems** | New hire profile (HRMS, Email, Slack, Jira/GitHub APIs) | Provisioned accounts & welcome kit | **Latency:** Minutes<br>**Cost:** Medium<br>**Explainability:** Step-by-step audit log<br>**Human Approval:** **Yes (IT/Manager check)** | **Agent** | Coordinates multi-step tool/API calls across 4 separate systems and handles exceptions dynamically. |

## Top 2 Problems Most Often Wrongly Solved with an LLM
1. **Invoice tax calculation:** Teams often feed invoice text into an LLM to compute GST and totals, but LLMs predict tokens probabilistically and make math mistakes—a **Python function** gives 100% accuracy in milliseconds at zero cost.
2. **Monthly payroll run (and Leave balance lookup):** Using an LLM to calculate salaries or look up exact database balances risks hallucinated numbers and adds unnecessary API cost when deterministic **Python + SQL** rules solve them reliably.
