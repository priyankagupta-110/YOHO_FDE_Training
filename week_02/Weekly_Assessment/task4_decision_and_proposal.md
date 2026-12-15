# Task 4: Solution Decision Framework & Technical Proposal

## Part 1: Solution Decision Framework (5 Business Problems)

| Problem | Input Type | Output Type | Constraints (Latency, Cost, Explainability) | Tool Choice | Human Review & AI Guardrails |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. GST calculation on invoices** | Structured numbers (subtotal, GST slab %) | Exact decimal currency value | Instant latency (<10 ms), near-zero cost, 100% deterministic accuracy | **Standard Code / Rules Engine** | **AI SHOULD NOT BE USED.** LLMs are probabilistic and can make arithmetic or tax-rate errors. |
| **2. Current leave balance of an employee** | Structured Employee ID | Integer (days remaining) | Instant latency (<50 ms), zero LLM cost, 100% factual accuracy | **SQL Database Query / HR API** | **AI SHOULD NOT BE USED.** Direct database lookup is faster, cheaper, and completely accurate. |
| **3. Ranking resumes for a role** | Unstructured PDFs + Job Description text | Ranked candidate list + match scores | Medium latency, low cost, high explainability (fairness & auditability) | **Embeddings + Cosine Similarity** | **HUMAN MUST REVIEW.** AI shortlists top candidates; HR must review all resumes to prevent bias and compliance risk. |
| **4. Answering questions from a 60-page contract** | Unstructured 60-page PDF + User Question | Natural language answer + page/section citations | 2–4 sec latency, low-medium cost, strict explainability (exact citations) | **RAG (Embeddings + Vector DB + LLM)** | **HUMAN MUST REVIEW.** Legal/operations staff must verify cited clauses before acting on or signing contracts. |
| **5. Forecasting next month's sales** | Historical time-series tabular data | Numerical forecast + confidence interval | Batch latency (nightly), low cost, clear feature drivers | **Classical ML / Time-Series (Prophet / XGBoost)** | **HUMAN MUST REVIEW.** Finance/ops must review anomalies before making inventory decisions. Do not use generative LLMs. |

---

## Part 2: 1-Page Technical Proposal — 60-Page Contract Q&A System

### 1. Recommended Approach
Build a **Retrieval-Augmented Generation (RAG)** pipeline rather than passing the entire 60-page contract into an LLM on every query:
* **Ingestion & Chunking:** Extract text from the contract PDF (using OCR if scanned), split it into **500-token chunks** with a **50-token overlap**, and attach metadata (`document_name`, `section_title`, `page_number`).
* **Retrieval:** Generate dense vector embeddings for each chunk and store them in a private vector database (e.g., FAISS or Chroma). At query time, retrieve the **top 4 most relevant chunks** via cosine similarity.
* **Grounded Generation:** Pass only the top 4 chunks to an LLM with `temperature=0` and a strict system prompt requiring it to answer **solely** from the provided context with exact page citations, or output *"I don't know"* when the clause is absent.

### 2. Data Requirements
* **Source Documents:** Machine-readable contract PDFs or DOCX files (plus OCR preprocessing for scanned agreements).
* **Structural Metadata:** Document ID, effective date, section headers, and page numbers for verifiable citations.
* **Evaluation Dataset:** A benchmark set of **30–50 real legal Q&A pairs** (including 5–10 unanswerable questions) curated by the legal team.

### 3. Evaluation Metric & Target
* **Retrieval Recall@4 (>= 95%):** The correct contract clause appears in the top 4 retrieved chunks at least 95% of the time.
* **Faithfulness / Groundedness (>= 98%):** Every claim in the generated answer is directly supported by retrieved contract text with zero hallucinated obligations, verified against the 50-question legal benchmark.

### 4. Estimated Build Time
* **Total Duration: 2 Weeks (10 Working Days)**
  * **Days 1–3:** PDF text extraction, metadata tagging, chunking pipeline, and vector index setup.
  * **Days 4–6:** Semantic retrieval pipeline, strict citation prompt engineering, and *"I don't know"* fallback logic.
  * **Days 7–10:** Evaluation on the 50-question legal test set, chat UI deployment, and legal team UAT.

### 5. Key Trade-Offs
* **Chunk Size (Precision vs. Context):** Smaller chunks (300 tokens) improve search precision for specific dates/numbers, whereas larger chunks (500–800 tokens) preserve surrounding legal exceptions; overlap balances both.
* **Latency vs. Accuracy:** Adding a cross-encoder re-ranker boosts retrieval precision by ~10% at the cost of ~1 second added latency.
* **Cost vs. Reasoning Depth:** Using a lightweight model (e.g., GPT-4o-mini / Llama-3-8B) keeps cost near ~$0.002/query, whereas complex multi-clause comparisons may require a larger reasoning model.

---

## Part 3: 3-Minute Presentation Pitch — "Why Not Just Ask ChatGPT?"

1. **Data Confidentiality & Compliance:** Uploading confidential 60-page vendor or client contracts into public ChatGPT risks exposing proprietary pricing, IP, and legal terms. A private RAG pipeline keeps all documents inside the company's secure cloud environment.
2. **Eliminating Hallucinations with Citations:** Public ChatGPT blends general legal knowledge with uploaded text and cannot guarantee exact clause citations. Our RAG system enforces `temperature=0`, restricts answers strictly to retrieved clauses, and provides mandatory page citations—saying *"I don't know"* when a clause does not exist.
3. **Lower Cost & Faster Latency at Scale:** A 60-page contract equals ~30,000 tokens. Sending the full document on every single question is slow and costly. RAG retrieves only the relevant ~2,000 tokens per query, cutting API token costs by **~85%** and scaling across hundreds of contracts.
