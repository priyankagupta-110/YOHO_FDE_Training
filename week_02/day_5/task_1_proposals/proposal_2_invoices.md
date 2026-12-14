# Technical Proposal 2: Predicting Late Invoice Payment
Prepared for: Client Finance / Accounts Receivable | Final version

## Problem
Roughly 30% of invoices are paid more than 7 days past their due date, creating cash-flow gaps. Collectors currently chase invoices strictly by due date, spreading effort evenly instead of targeting high-risk accounts. **Goal:** Score every open invoice for late-payment risk so collectors prioritize the riskiest 20% first and reduce average days-late by ≥15%.

## Recommended Approach

| Approach | Strengths | Weaknesses | Verdict |
| :--- | :--- | :--- | :--- |
| **Simple Rule** | Built in 1 day, fully transparent, works for any history | Ignores invoice size, terms, and seasonality | Baseline + fallback |
| **Logistic Regression** | Interpretable, quick to train, needs less data | Misses non-linear feature interactions | Benchmark |
| **Gradient-Boosted Trees (XGBoost)** | Best on structured tabular data; outputs risk scores | Harder to explain; needs monitoring | **Core Model** |

**Choice:** XGBoost trained on historical ERP data, keeping the simple rule ("late twice before") as a baseline and fallback for brand-new customers. Features (strictly known at invoice issue date to avoid leakage): customer payment history (% late, average days late, last 3 delays), invoice amount ratio, payment terms (Net 15/30/60), month-end/holiday flags, and open balance.

## Data Requirements
* Minimum 10,000 historical invoices with known payment dates (including ≥1,500 late invoices) spanning ≥12 months and ≥300 customers.
* Days 1–3 data quality gate: confirm exact "late" definition, remove duplicates/credit notes, verify `paid_date >= issue_date`, check missingness, and audit for target leakage.

## Evaluation Metric
* **Primary Target:** ROC-AUC ≥ 0.80 (rule baseline expected ~0.65–0.70) and **Precision ≥ 55% at Recall ≥ 70%** on a time-based hold-out (latest 2–3 months).
* **Why not accuracy alone:** With 70% on-time invoices, a dummy model predicting "always on time" gets 70% accuracy while catching zero late payers.
* **Go/No-Go:** If AUC is below 0.72 or data volume falls below 10,000 rows, ship Logistic Regression + rule fallback instead.

## Estimated Build Time
**15 working days (~4 weeks elapsed):** Data audit (3d), feature engineering (3d), model training & tuning (3d), time-based validation & threshold setup (2d), weekly scoring pipeline & report (3d), handover (1d), followed by a 4-week shadow run. Client provides ERP invoice/customer exports and a finance contact (~2 hrs/week).

## Key Trade-offs
* **Rule vs. ML:** XGBoost lifts AUC by ~0.10–0.15 over rules but requires ongoing monitoring and feature explanations (mitigated by displaying top 3 risk reasons per invoice).
* **Threshold Tuning:** A lower risk cutoff catches more late invoices but wastes collector hours and risks annoying loyal customers.
* **Risks:** Economic shifts alter customer payment habits, requiring monthly drift checks and quarterly retraining.

## Assumptions
* "Late" is strictly defined as paid >7 days after the due date for B2B customers (~2,000 invoices/month, ~3 years of ERP history).
* Collections staff have capacity to proactively follow up on the top 20% highest-risk open invoices weekly; no external credit bureau data is used.
