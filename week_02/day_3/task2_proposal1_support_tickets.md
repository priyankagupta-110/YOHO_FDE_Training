# Technical Proposal 1: Auto-Categorise Support Tickets

## 1. Problem
Customer support receives hundreds of incoming tickets daily across multiple categories (Billing, Technical Bug, Account Access, Feature Request, General Inquiry). Manual sorting delays first-response times and routes tickets to the wrong teams. We need an automated system to categorize tickets accurately as soon as they arrive.

## 2. Recommended Approach
We recommend a **Supervised ML Text Classifier** (TF-IDF / Sentence Embeddings + Logistic Regression or LightGBM).

| Approach | Pros | Cons | Decision |
| :--- | :--- | :--- | :--- |
| **Keyword Rules (`if/else`)** | Instant (<5 ms), zero cost, transparent | Fails on synonyms, typos, and multi-topic tickets | Not chosen (too brittle) |
| **Supervised ML Classifier** | Fast (<20 ms), low hosting cost, outputs confidence scores, handles synonyms | Requires ~1,500+ labelled past tickets | **Recommended** |
| **LLM Zero-Shot Classification** | Works without training data; understands complex phrasing | High API cost at scale, slower latency (1-2s), overkill for fixed tags | Not chosen (too expensive) |

## 3. Data Requirements
* **Training Data:** Minimum **1,500 - 2,000 historical support tickets** (at least **200 - 300 labelled tickets per category**) with `subject`, `description`, and verified `category`.
* **Client Must Provide:** CSV/database export of the last 6-12 months of resolved tickets, the official list of active categories, and a staging API/webhook for testing.

## 4. Evaluation Metric
* **Primary Metric:** **Macro F1-Score** (gives equal weight to smaller and larger categories so rare ticket types are not ignored) alongside **Per-Category Accuracy**.
* **Target:** **Macro F1 >= 0.85** and **>= 85% accuracy** across all categories before full auto-routing goes live.

## 5. Estimated Build Time
**5 Working Days Total:**
* **Day 1:** Data audit, text cleaning (removing signatures/HTML), and checking class balance.
* **Day 2-3:** Training and comparing baseline models (TF-IDF + Logistic Regression vs. Embeddings + Classifier).
* **Day 4:** Setting confidence thresholds and building a lightweight FastAPI endpoint.
* **Day 5:** Staging integration test, documentation, and team handover.

## 6. Key Trade-offs
* **Automation Coverage vs. Misrouting Risk:** Using a high confidence threshold (`>= 0.80`) keeps auto-routed accuracy above 90%, while routing uncertain tickets (`< 0.80`) to a human queue instead of risking wrong team assignment.
* **Maintenance vs. API Cost:** An ML classifier requires periodic retraining when new ticket categories are introduced, but avoids recurring per-ticket LLM API costs.

## Bonus Challenge: Top 2 Failure Cases & Human Handling
1. **Multi-Issue / Ambiguous Tickets:** A user writes *"My app crashed and I was charged twice"* (spans both *Technical Bug* and *Billing*). **Human Handling:** When the top two class probabilities are close or confidence is `< 0.75`, route the ticket to a `Needs Triage` queue so a human agent can split it into two linked tickets.
2. **New Outage or Unseen Error Codes:** A sudden new bug introduces unfamiliar error messages not present in historical data. **Human Handling:** Support leads review a daily low-confidence queue, manually assign outage tickets, and label them for the next weekly retraining cycle.
