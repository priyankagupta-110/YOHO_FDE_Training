# Technical Proposal 3: Answer HR Policy Questions

## 1. Problem
Employees frequently ask repetitive questions about leave rules, reimbursements, remote work, and benefits buried across multiple HR policy PDFs. Searching long documents manually wastes employee time and overloads HR staff with routine inquiries. We need an AI assistant that provides fast, accurate, citation-backed answers.

## 2. Recommended Approach
We recommend **RAG (Retrieval-Augmented Generation) + LLM**. HR policy PDFs are chunked and stored in a vector database; when an employee asks a question, the system retrieves the top relevant policy sections and passes them to an LLM to generate a grounded answer with document citations.

* **Why NOT Fine-Tuning:** HR policies (leave quotas, allowance limits, tax rules) change regularly; fine-tuning bakes static facts into model weights, is expensive to retrain after every policy update, and cannot reliably cite exact policy clauses.
* **Why NOT Plain Keyword Search:** Employees ask questions in everyday language (*"Can I carry forward unused holidays?"*) that do not match formal PDF headings (*"Annual Earned Leave Encashment & Carry-Over"*), causing keyword search to miss relevant rules.

## 3. Data Requirements
* **Policy Documents:** Official HR Policy PDFs/DOCX files (Leave Policy, Travel & Expense, Code of Conduct, Benefits, Appraisal).
* **Update Frequency:** Automatic re-indexing whenever HR uploads a revised policy PDF (typically **monthly or quarterly**, taking <2 minutes).
* **Access Control by Employee Grade:** Role-based metadata filtering (`employee_grade`, `location`, `employment_type`) enforced before retrieval so general staff only retrieve standard policies while Grade-specific benefits (e.g., Executive/Manager allowances) are accessible only to authorized employee grades.

## 4. Evaluation Metric
* **Chosen Metrics:**
  1. **Faithfulness:** Verifies that every statement in the answer is strictly supported by the retrieved policy chunks (no hallucinated rules).
  2. **Answer Relevancy:** Measures how directly the response answers the employee's question.
  3. **Retrieval Precision:** Measures whether the top-3 retrieved chunks contain the exact policy clause needed.
* **Targets:** **Faithfulness >= 0.95**, **Answer Relevancy >= 0.90**, and **Retrieval Precision >= 0.85** on a 50-question HR golden test set.

## 5. Estimated Build Time
**7 Working Days Total:**
* **Day 1-2:** PDF parsing, chunking strategy, and tagging chunks with employee-grade metadata.
* **Day 3-4:** Vector indexing, semantic + hybrid retriever setup, and strict grounding prompt design.
* **Day 5:** Employee-grade access control integration with company SSO/login profile.
* **Day 6-7:** Evaluation on 50 HR test questions, chat interface integration, and HR sign-off.

## 6. Key Trade-offs
* **Hallucination Risk vs. Speed:** Enforcing strict grounding prompts (*"Answer ONLY from the provided policy context; otherwise say I don't know"*), citation verification, and `temperature = 0.0` adds ~0.5-1 second of response time compared to an ungrounded LLM, but prevents fabricated HR policies.
* **Where a Human Should Be Involved:** Sensitive queries involving **disciplinary actions, harassment/grievance complaints, medical/maternity exceptions, or compensation/termination disputes** must automatically escalate to a human HR representative instead of an automated chat answer.

## Bonus Challenge: Monthly Cost Estimate (200 Employees x 5 Questions/Month)
* **Total Monthly Queries:** 200 employees x 5 questions = **1,000 questions/month**.
* **Estimated Token Usage per Query:** ~1,200 input tokens (system prompt + 3 retrieved policy chunks + question) and ~250 output tokens (grounded answer + citation) = **1,200,000 input tokens** and **250,000 output tokens** per month.
* **Estimated Monthly LLM API Cost** *(using `gpt-4o-mini` at $0.15 / 1M input tokens and $0.60 / 1M output tokens)*:
  * Input cost: `1.2 x $0.15 = $0.18`
  * Output cost: `0.25 x $0.60 = $0.15`
  * **Total Monthly LLM Cost:** **~$0.33 USD / month** (~Rs. 28/month) — plus ~$0-$15/month depending on whether open-source FAISS/Chroma or a managed vector database is used.
