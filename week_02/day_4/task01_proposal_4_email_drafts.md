# Proposal 4: Personalised Email Drafts

## 1. Problem Statement
Sales and support teams spend too much time writing repetitive emails manually, leading to slow response times and inconsistent brand messaging.

## 2. Proposed Solution & Architecture
We recommend using an **LLM (e.g., GPT-4o-mini or Claude 3 Haiku)** powered by a **structured prompt**. The system pulls customer metadata from the **CRM** (name, recent purchase, ticket history) and injects it into the prompt to generate a tailored draft. 
* **Human-in-the-Loop:** A human agent **must approve** the draft before sending. LLMs can hallucinate facts or misread sensitive customer moods, so human review guarantees safety and accuracy before external communication.

## 3. Data Requirements
* **Customer Fields:** Name, company, recent interactions, product tier, and open issue status.
* **Tone Guidelines:** A short style guide (e.g., polite, concise, empathetic, no jargon).
* **Few-Shot Examples:** 20 human-approved sample emails representing common scenarios.

## 4. Evaluation Methods
* **Human Rating:** Agents rate draft quality on a **1–5 scale** before sending.
* **Edit Distance (Levenshtein):** Measures how many characters the human changed between the AI draft and the final sent email (lower edits = better drafts).
* **Tone Checklist:** Automated or manual check verifying greeting, empathy, and sign-off rules.

## 5. Trade-offs & Risks
* **Personalisation vs. Privacy:** Sending detailed CRM data to external LLM APIs increases data privacy risks; PII (Personally Identifiable Information) masking is required.
* **Cost per Email:** Higher-tier models write better drafts but increase API costs per email generated.
* **Risk of Wrong Facts:** The LLM might invent discounts or policies if not strictly grounded in CRM data.

## 6. Next Steps / Recommendation
Start with a 2-week pilot for 5 support agents using human-in-the-loop approval and track the average edit distance.
