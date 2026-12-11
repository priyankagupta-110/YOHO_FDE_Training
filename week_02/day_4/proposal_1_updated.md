Proposal 1: Automated Support Ticket Classification


1. Problem Statement

Customer support agents manually read and route incoming tickets across Account, Billing, and Technical queues, causing slow first-response times and misrouted tickets.

2. Proposed Solution & Architecture

We recommend an automated text classification pipeline using Sentence Embeddings (all-MiniLM-L6-v2) + Logistic Regression (with TF-IDF + Logistic Regression as a lightweight fallback). Incoming tickets are encoded into dense semantic vectors and classified into one of the three categories, routing high-confidence tickets automatically and sending low-confidence tickets to human triage.

3. Data Requirements

• Historical Tickets: Labelled support tickets (text + category label) balanced across Account, Billing, and Technical.
• Validation Dataset: A held-out test split to benchmark accuracy and inspect confusion matrices before deployment.

4. Evaluation Methods & Experiment Results (Updated)

We benchmarked three approaches on a balanced dataset of 40 support tickets (30 Train / 10 Test):
• Keyword-Rule Baseline Accuracy: 0.80 (8/10 correct)
• TF-IDF + Logistic Regression Accuracy: 0.90 (9/10 correct)
• Sentence Embeddings (all-MiniLM-L6-v2) + Logistic Regression Accuracy: 1.00 (10/10 correct)

Confusion Matrix & Error Analysis

• TF-IDF Limitation: Misclassified "Need an itemized statement for last quarter payments" as Account instead of Billing because exact word matching struggled with plural/unseen phrasing ("payments" vs. "payment").
• Sentence Embeddings Advantage: Achieved a clean diagonal confusion matrix ([[4, 0, 0], [0, 3, 0], [0, 0, 3]]) with zero misclassifications by capturing the semantic link between "itemized statement", "payments", and "invoice".

5. Trade-offs & Risks

• TF-IDF vs. Sentence Embeddings: TF-IDF is faster and requires zero heavy model dependencies (0.90 accuracy), whereas Sentence Embeddings deliver higher accuracy (1.00) on varied phrasing at the cost of slightly higher compute/memory overhead.
• Misrouting Risk: Sending a critical Technical or Billing ticket to the wrong team delays resolution; setting a confidence threshold ensures uncertain tickets go to a human queue.

6. Next Steps / Recommendation

Deploy Sentence Embeddings + Logistic Regression as our primary ticket-routing classifier (with TF-IDF + Logistic Regression as a fast fallback), as it outperformed the keyword-rule baseline by 20% (1.00 vs. 0.80) and eliminated vocabulary-mismatch errors.