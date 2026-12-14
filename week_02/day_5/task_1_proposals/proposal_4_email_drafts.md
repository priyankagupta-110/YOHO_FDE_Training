# Technical Proposal 4: Personalised Email Drafts
Prepared for: Sales & Account Management | Final version

## Problem
Account managers spend ~45 minutes per day manually reading CRM notes and drafting personalized follow-up emails, causing inconsistent messaging and slow outreach. **Goal:** Generate tailored, context-aware email drafts inside the CRM in <5 seconds, reducing email drafting time by ≥50% while maintaining human oversight.

## Recommended Approach

| Approach | Strengths | Weaknesses | Verdict |
| :--- | :--- | :--- | :--- |
| **Static Email Templates** | Zero cost, zero hallucination risk | Generic; ignores recent customer interactions | Baseline only |
| **Autonomous LLM Sender** | Fully automated outreach | High risk of sending wrong facts or awkward tone | Rejected |
| **LLM + Structured Prompt + Human Review** | Tailored to CRM context, fast, safe | Requires human click before sending; small API cost | **Core Engine** |

**Choice:** LLM with a structured prompt fed verified CRM fields and few-shot examples, strictly enforcing **Human-in-the-Loop approval before sending**. Because CRM notes can contain shorthand or outdated context, a human rep must review and click "Send."

## Data Requirements
* Structured CRM fields: customer name, company, role, product tier, last purchase date, and last 3 support/call summaries.
* Written brand tone guide (concise, polite, action-oriented) plus 20 human-approved sample emails across common outreach scenarios.
* Benchmark test set of 50 real CRM customer profiles evaluated by senior account managers.

## Evaluation Metric
* **Human Quality Rating ≥ 4.0 / 5.0** across 50 test drafts graded by sales leads.
* **Edit Distance ≤ 25%** (reps modify less than a quarter of the generated text before sending).
* **Tone & Fact Checklist Pass Rate ≥ 95%** (zero hallucinated discounts, dates, or product features).

## Estimated Build Time
**10 working days (~2 weeks elapsed):** CRM field mapping & PII sanitization (2d), prompt design with 20 few-shot examples (3d), CRM sidebar/button integration (3d), evaluation & prompt tuning (1d), handover (1d). Client provides CRM sandbox access, tone guide, and 20 sample emails by Day 2.

## Key Trade-offs
* **Personalisation vs. Privacy:** Injecting rich CRM history improves draft quality, so sensitive financial or personal fields are masked before sending prompts to the cloud LLM.
* **Cost vs. Latency:** Generating ~3,000 drafts/month costs ~$15/month using a mid-tier LLM and takes ~2–3 seconds per draft, well within human workflow expectations.

## Assumptions
* Account managers manually review, edit if needed, and send every email (zero autonomous sending).
* CRM records contain clean, English-language activity notes updated within the last 30 days.

