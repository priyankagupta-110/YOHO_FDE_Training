# Technical Proposal 5: Detect Duplicate Customer Records
Prepared for: CRM Data Operations | Final version

## Problem
Approximately 8–10% of CRM customer profiles are duplicates caused by spelling variations or formatting differences (e.g., "Arun Kumar" vs "Arun K."), leading to duplicate outreach and fragmented billing histories. **Goal:** Detect ≥85% of duplicate records with ≥95% auto-merge precision while routing ambiguous matches to a human review queue.

## Recommended Approach

| Approach | Strengths | Weaknesses | Verdict |
| :--- | :--- | :--- | :--- |
| **Exact SQL Match** | Instant, 100% precision | Misses initials, typos, and address abbreviations | Layer 1 (Auto-merge) |
| **Fuzzy Matching (`rapidfuzz`)** | Catches typos/initials ("Arun K" vs "Arun Kumar") | Struggles with nicknames or reordered company names | **Layer 2 (Core)** |
| **Text Embeddings** | Captures semantic similarity in addresses/names | Slower; similarity scores harder to interpret | Layer 3 (Tie-breaker) |

**Choice:** Three-layer deduplication pipeline. Layer 1 auto-merges exact normalized email/phone matches. Layer 2 scores name + address pairs using `rapidfuzz` (validated in Day 4 testing at threshold 85: Precision 0.83, Recall 0.83). Layer 3 applies embeddings on borderline scores (80–94) before routing them to a human review queue.

## Data Requirements
* Full CRM customer export: customer ID, full name, phone number, email address, billing address, and city.
* Standardized preprocessing rules (lowercase text, trimmed whitespace, stripped punctuation, 10-digit phone normalization).
* Labelled gold test set of 500 customer pairs (150 verified true duplicates, 350 distinct customers).

## Evaluation Metric
* **Auto-Merge Precision ≥ 0.95** (priority metric: accidentally merging two different customers corrupts billing and is costly to undo).
* **Overall Recall ≥ 0.85** across auto-merge and the human review queue combined.
* **Go/No-Go:** Pairs scoring ≥95% auto-merge; pairs scoring 80–94% go to human review; pairs <80% are ignored.

## Estimated Build Time
**14 working days (~3 weeks elapsed):** Data cleaning & normalization scripts (3d), SQL + `rapidfuzz` + embedding pipeline (4d), threshold tuning on 500 gold pairs (3d), human review queue report/UI (3d), handover (1d). Client provides CRM export and a data steward (~2 hrs/week) to label gold pairs.

## Key Trade-offs
* **Precision vs. Recall:** Prioritizing ≥95% precision means some true duplicates fall into the manual review queue rather than auto-merging, protecting data integrity.
* **Auto-Merge vs. Human Queue:** Lowering the auto-merge cutoff reduces manual review effort (~50 pairs/week) but increases the risk of irreversible merge errors.

## Assumptions
* CRM database holds ~50,000 customer records and deduplication runs as a weekly batch job rather than real-time.
* A data steward is available to review ~50 flagged borderline pairs per week and approve merges.
