# Proposal 5: Detect Duplicate Customer Records

## 1. Problem Statement
Duplicate customer profiles clutter the CRM, causing fragmented support history, inaccurate customer reporting, and wasted marketing spend.

## 2. Proposed Solution & Architecture
We recommend a **layered matching approach** rather than relying on a single method:
1. **Layer 1 - Exact SQL Matching:** Fast, zero-cost check for identical email addresses or phone numbers.
2. **Layer 2 - Fuzzy String Matching (`rapidfuzz`):** Catches typos, initials, and punctuation differences in names and addresses (e.g., "Arun Kumar" vs "Arun Kumar." or "Arun K").
3. **Layer 3 - Embeddings:** Captures semantic variations (e.g., "St." vs "Street" or company name abbreviations) for records that fall below fuzzy thresholds.

### Pipeline Flow Diagram (Bonus)
`New Customer Record` ➔ `[Layer 1: Exact SQL Match]` ➔ *(No Match)* ➔ `[Layer 2: Fuzzy String Match (rapidfuzz)]` ➔ *(Uncertain)* ➔ `[Layer 3: Embeddings]` ➔ `[Score >= 85?]` ➔ **Yes:** Route to Human Review Queue / **No:** Create New Record

## 3. Data Requirements
* **Customer Fields:** Full Name, Phone Number, Email Address, and Physical Address.
* **Ground Truth Dataset:** A labelled sample of confirmed true duplicates and non-duplicates to tune similarity thresholds.

## 4. Evaluation Methods & Experiment Results
We evaluate the pipeline using **Precision** and **Recall**:
* **Why Precision Matters More:** Merging two *different* customers (a false positive) corrupts account data and is very costly to untangle, whereas missing a duplicate (a false negative) is easily fixed later.
* **Validation Results:** Tested `rapidfuzz` across 20 sample records (containing 6 near-duplicates) at thresholds 80, 85, and 90:
  * **Threshold 80:** Precision `0.60`, Recall `1.00`
  * **Threshold 85:** Precision `0.86`, Recall `1.00`
  * **Threshold 90:** Precision `1.00`, Recall `0.50`
* **Conclusion:** At **Threshold 85**, `rapidfuzz` achieved **0.86 precision** and **1.00 recall**, making it the optimal cutoff to route suspected duplicates into a human review queue without missing true matches.

## 5. Trade-offs & Risks
* **Automatic Merge vs. Human Review Queue:** Automatic merging saves manual effort but risks permanent data loss on false positives. Routing matches scoring **85–89** to a **human review queue** (while auto-merging only 90+ exact/near-exact matches) prevents bad merges at the cost of a small manual review workload.

## 6. Next Steps / Recommendation
Deploy the layered SQL + `rapidfuzz` pipeline in shadow mode for two weeks using a **similarity threshold of 85** to validate queue volume before enabling live CRM merges.
