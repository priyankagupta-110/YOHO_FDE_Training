# Week 3 Weekly Assessment: ML/AI Fundamentals + Decision Framework

## Repository Structure
* `task1_model_eval.py` — Data quality audit, cleaning (`tickets_raw.csv` -> `tickets_clean.csv`), Baseline vs. TF-IDF + LogisticRegression evaluation, error analysis, and KMeans clustering.
* `task2_semantic_search.py` — Custom NumPy cosine similarity, 12-FAQ semantic search vs. keyword search comparison.
* `task3_llm_experiments.py` — `tiktoken` token counting, monthly LLM cost estimation, temperature determinism vs. creativity test, and hallucination guardrails.
* `task4_decision_and_proposal.md` — 5-problem Solution Decision Framework, 1-page Contract Q&A RAG proposal, and 3-minute pitch (*"Why not just ask ChatGPT?"*).

---

## Task 1: Data Audit & Model Evaluation
* **Data Audit & Cleaning:** Started with `46` raw support tickets (`6.52%` missing text, `6.52%` missing category, `5` normalized duplicates, and mixed casing). Cleaned to **`38` unique, standardized rows** (`14` Billing, `12` Technical, `12` Account).
* **Model Results (80/20 Stratified Split):**
  * **Baseline (`DummyClassifier` most_frequent):** Accuracy `0.38` | Macro F1 `0.18`
  * **TF-IDF + LogisticRegression:** Accuracy `0.88` | Macro F1 `0.89` (`+0.50` accuracy lift over baseline)
* **Unsupervised KMeans vs. Real Categories:**
  1. Without labels, KMeans grouped tickets strictly by overlapping high-weight keywords (`account/user`, `error/crashes`, `invoice/payment`).
  2. Each cluster centered around one dominant category, showing that TF-IDF captures basic topic structure without supervision.
  3. Cluster purity remains slightly lower than supervised Logistic Regression because shared generic words pull edge-case tickets into neighboring clusters.

---

## Task 2: Embeddings & Semantic Search

| Query | Keyword Result | Semantic Result |
| :--- | :--- | :--- |
| **I cannot log in** | No keyword match found | To reset a forgotten password, click 'Forgot Password' on the SSO login screen. (`0.367`) |
| **when is salary credited** | Annual paid time off is 20 days and must be requested through the HR portal. *(Wrong)* | Monthly salaries are disbursed to your bank account on the last working day of the month. (`0.536`) |
| **work from home rules** | Employees are allowed to work remotely up to 3 days per week with manager approval. | Employees are allowed to work remotely up to 3 days per week with manager approval. (`0.402`) |

* **Where Semantic Search Wins:** On `"I cannot log in"` (no exact word overlap with `"forgotten password"` / `"login"`) and `"when is salary credited"` (keyword search matched the stop-word `"is"` in the PTO policy, whereas embeddings matched `"salary credited"` with `"salaries are disbursed"`).

---

## Task 3: Tokens, Cost, Temperature & Hallucination

### 1. Token Count & Words Per Token (`tiktoken` `cl100k_base`)

| Text | Words | Tokens | Words/Token |
| :--- | :---: | :---: | :---: |
| `Hello world!` | 2 | 3 | 0.67 |
| `Artificial intelligence is transforming enterprise customer support.` | 7 | 9 | 0.78 |
| `Antidisestablishmentarianism is a famously long English word.` | 7 | 13 | 0.54 |
| `def calculate_gst(amount): return round(amount * 0.18, 2)` | 7 | 18 | 0.39 |

### 2. Monthly Cost Estimate (`300` chats/day, `1,200` input + `300` output tokens)
* **Monthly Volume:** `9,000` chats (`10,800,000` input tokens + `2,700,000` output tokens)
* **Estimated Cost ($0.15/1M input, $0.60/1M output):** `$1.62` input + `$1.62` output = **`$3.24 / month`**

### 3. Temperature Variation (`temperature=0.0` vs. `1.0`)

| Run | Temperature = 0.0 (Deterministic) | Temperature = 1.0 (Creative/Varied) |
| :---: | :--- | :--- |
| 1 | Code the future, today. | Build the future, today. |
| 2 | Code the future, today. | Build tomorrow, today. |
| 3 | Code the future, today. | Building tomorrow, today. |
| 4 | Code the future, today. | Code the Future. |
| 5 | Code the future, today. | Build tomorrow, today. |

### 4. Hallucination Control

| Prompt Type | Model Response |
| :--- | :--- |
| **Without guardrail** | The 2025 Bengaluru Underground Submarine Racing Cup is a fictional event that does not exist, so there is no winner. |
| **With `"Say I don't know if unsure"`** | I don't know. |

---

## Task 4: Decision Framework & Proposal
See [`task4_decision_and_proposal.md`](./task4_decision_and_proposal.md) for the 5-problem Solution Decision Framework, human-in-the-loop guardrails, 1-page Contract Q&A RAG technical proposal, and 3-minute pitch notes.
