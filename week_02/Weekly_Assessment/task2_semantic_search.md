### Task 2: Embeddings & Semantic Search Comparison

| Query | Keyword Result | Semantic Result |
| :--- | :--- | :--- |
| **I cannot log in** | No keyword match found | To reset a forgotten password, click 'Forgot Password' on the SSO login screen. (`0.367`) |
| **when is salary credited** | Annual paid time off is 20 days and must be requested through the HR portal. *(Wrong)* | Monthly salaries are disbursed to your bank account on the last working day of the month. (`0.536`) |
| **work from home rules** | Employees are allowed to work remotely up to 3 days per week with manager approval. | Employees are allowed to work remotely up to 3 days per week with manager approval. (`0.402`) |

#### 2 Queries Where Semantic Search Wins & Why
1. **`"I cannot log in"`:** Keyword search found zero matching words because the FAQ uses `"login"` (one word) and `"forgotten password"`. Semantic search understands user intent and retrieves the password reset FAQ.
2. **`"when is salary credited"`:** Keyword search failed by matching the trivial word `"is"` in the PTO policy, while missing `"salary"` vs. `"salaries"`. Semantic embeddings recognize that `"salary credited"` and `"salaries are disbursed"` carry the exact same meaning.
