# Technical Proposal 3: Answer HR Policy Questions
Prepared for: Internal HR Operations | Final version

## Problem
Employees send ~200 repetitive questions per month to HR regarding leave, payroll, travel, and remote work policies buried inside 60+ pages of PDF manuals. Manual replies take hours and distract HR staff from complex employee cases. **Goal:** Deploy an internal Q&A assistant that answers policy questions in <5 seconds with exact document citations, deflecting ≥70% of routine HR tickets.

## Recommended Approach

| Approach | Strengths | Weaknesses | Verdict |
| :--- | :--- | :--- | :--- |
| **Plain Keyword Search** | Fast, zero AI cost | Misses synonyms ("WFH" vs "remote work") | Baseline only |
| **Fine-Tuned LLM** | Learns internal company style | Expensive; gives outdated answers when policies change | Rejected |
| **RAG + LLM** | Grounds answers in live PDFs, cites exact pages | Requires clean chunking; minor hallucination risk | **Core Engine** |

**Choice:** Retrieval-Augmented Generation (RAG) with role-based metadata filtering. Unlike fine-tuning, updating a policy in RAG only requires re-indexing the updated PDF. Unlike keyword search, vector embeddings understand natural employee phrasing.

## Data Requirements
* Approved, up-to-date HR policy PDFs (leave, reimbursement, WFH, payroll, code of conduct) formatted as searchable text.
* Metadata tags on each document specifying applicable employee grade, location, and effective date.
* Gold evaluation set of 100 real employee questions paired with verified ground-truth answers and exact source page numbers.

## Evaluation Metric
* **Faithfulness ≥ 0.95** (answers must rely strictly on retrieved policy text with zero fabricated rules).
* **Answer Relevancy ≥ 0.85** and **Retrieval Precision@3 ≥ 0.80** across the 100-question gold test set.
* **Go/No-Go:** If Faithfulness scores below 0.90 during testing, restrict the system to returning verbatim policy paragraphs instead of synthesized summaries.

## Estimated Build Time
**12 working days (~3 weeks elapsed):** PDF audit & chunking strategy (3d), vector database & grade-level access setup (3d), RAG prompt & citation formatting (3d), evaluation on 100 Q&As (2d), handover & HR admin guide (1d). Client provides signed-off policy PDFs and HR reviewer time (~3 hrs/week).

## Key Trade-offs
* **Hallucination Risk vs. Speed:** Enforcing strict citation verification and "say I don't know if unverified" rules adds ~1 second latency but prevents costly policy misinformation.
* **Human-in-the-Loop:** Sensitive queries (resignation, medical/maternity leave, disciplinary disputes, salary negotiation) automatically bypass the bot and route directly to a human HR partner.

## Assumptions
* ~200 employees asking ~5 questions/month (~1,000 queries/month; estimated LLM + embedding API cost under $5/month).
* All HR documents are English text-based PDFs (not scanned images) and policies update no more than once per month.
