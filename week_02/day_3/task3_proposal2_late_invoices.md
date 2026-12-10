# Technical Proposal 2: Predict Late Invoice Payment

## 1. Problem
Late invoice payments disrupt cash flow and force finance teams to chase overdue accounts reactively. By predicting at invoice creation which bills are likely to be paid late, the finance team can send early reminders and prioritize follow-ups before the due date passes.

## 2. Recommended Approach
We recommend a **Supervised ML Model for Structured Tabular Data (XGBoost or Random Forest)**. Tree-based ensemble models handle numerical and categorical billing fields cleanly, capture interactions (such as large invoice amounts combined with longer payment terms), and provide clear feature-importance explanations.

**Required Features:**
* **Customer History:** Historical late-payment rate (`%`), average days past due on previous invoices, total past invoices, and customer tenure.
* **Invoice Attributes:** Invoice amount, currency, line-item count, and invoice type (recurring vs. one-time).
* **Payment Terms & Timing:** Payment terms (`Net 15`, `Net 30`, `Net 60`), issue-to-due days, and whether the due date falls on a weekend or month-end.

## 3. Data Requirements
* **Minimum Volume:** At least **3,000 - 5,000 closed historical invoices** over 12+ months with clear binary **labelled outcomes** (`1 = Paid Late`, `0 = Paid On Time`), including at least **400+ late-payment examples**.
* **Data Quality Checks First:**
  1. Exclude currently open/unpaid invoices whose due dates have not yet passed (avoids false labels).
  2. Check for missing `due_date` / `payment_date` records and remove negative or zero-value test invoices.
  3. Prevent **data leakage** by excluding post-invoice fields (such as *reminder emails sent after due date*).

## 4. Evaluation Metric
* **Chosen Metrics:** **ROC-AUC** (measures ranking quality across all risk thresholds) and **Precision / Recall** on the `Late Payment` class.
* **Target:** **ROC-AUC >= 0.82** and **Recall >= 0.75** (catching at least 75% of late invoices while keeping Precision >= 65%).
* **Why Accuracy Alone Is Misleading:** Invoice datasets have strong **class imbalance**—if 90% of invoices are paid on time and 10% are late, a dummy model that predicts *"On Time"* for every invoice gets **90% accuracy** while catching **0%** of late payments.

## 5. Estimated Build Time
**6 Working Days Total:**
* **Day 1-2:** Billing/ERP data extraction, leakage check, and data quality cleanup.
* **Day 3:** Feature engineering (rolling customer payment history) and time-based train/test split.
* **Day 4-5:** Training Random Forest and XGBoost models, threshold tuning, and feature-importance analysis.
* **Day 6:** Daily batch risk-scoring pipeline and finance priority list export.

## 6. Key Trade-offs
* **Simple Rule vs. ML Model:** A simple rule like *"flag customers late twice before"* takes an hour to build and is easy to explain, but it misses first-time late payers with unusually large invoices and penalizes loyal customers who were late once due to a billing dispute. An **ML model** combines history, invoice size, and payment terms for higher recall, at the cost of data preparation and periodic retraining.
