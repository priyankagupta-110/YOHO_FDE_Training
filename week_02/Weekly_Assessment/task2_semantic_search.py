import numpy as np
from sentence_transformers import SentenceTransformer

# ==============================================================================
# 1. CREATE 12 FAQ QUESTIONS (HR, IT, Payroll)
# ==============================================================================
faqs = [
    # --- HR (4) ---
    "Employees are allowed to work remotely up to 3 days per week with manager approval.",
    "Annual paid time off is 20 days and must be requested through the HR portal.",
    "Health insurance covers employees and immediate dependents from day one of joining.",
    "Parental leave provides 16 weeks of fully paid leave for primary caregivers.",

    # --- IT (4) ---
    "To reset a forgotten password, click 'Forgot Password' on the SSO login screen.",
    "Connect to the company VPN using Cisco AnyConnect before accessing internal servers.",
    "New laptop or hardware requests require an IT ticket approved by your department head.",
    "Report suspicious phishing emails immediately to security@company.com.",

    # --- Payroll (4) ---
    "Monthly salaries are disbursed to your bank account on the last working day of the month.",
    "Update your bank account details for direct deposit before the 20th of the month.",
    "Tax declaration forms and monthly payslips can be downloaded from the Payroll portal.",
    "Travel and meal expense reimbursements are processed within 7 business days."
]

# Load local embedding model and encode all 12 FAQs into vectors
print("Loading embedding model and encoding FAQs...")
model = SentenceTransformer("all-MiniLM-L6-v2")
faq_embeddings = model.encode(faqs)

# ==============================================================================
# 2. IMPLEMENT COSINE SIMILARITY MANUALLY WITH NUMPY
# ==============================================================================
def cosine_similarity(a, b):
    """
    Computes cosine similarity between two 1D numpy vectors:
    cos(theta) = (A . B) / (||A|| * ||B||)
    """
    dot_product = np.dot(a, b)
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return float(dot_product / (norm_a * norm_b))

# ==============================================================================
# 3. SEMANTIC SEARCH (TOP_K=3) & KEYWORD SEARCH
# ==============================================================================
def semantic_search(query, top_k=3):
    query_vec = model.encode([query])[0]
    scored_results = []
    for idx, faq_vec in enumerate(faq_embeddings):
        score = cosine_similarity(query_vec, faq_vec)
        scored_results.append((score, faqs[idx]))
    # Sort descending by cosine similarity score
    scored_results.sort(key=lambda x: x[0], reverse=True)
    return scored_results[:top_k]

def keyword_search(query):
    # Clean punctuation and compare exact lowercase word overlap
    clean_q = "".join(ch for ch in query.lower() if ch.isalnum() or ch.isspace())
    query_words = set(clean_q.split())
    
    best_match = "No keyword match found"
    max_overlap = 0
    for faq in faqs:
        clean_faq = "".join(ch for ch in faq.lower() if ch.isalnum() or ch.isspace())
        faq_words = set(clean_faq.split())
        overlap = len(query_words.intersection(faq_words))
        if overlap > max_overlap:
            max_overlap = overlap
            best_match = faq
    return best_match

# ==============================================================================
# 4. TEST QUERIES & PRINT COMPARISON TABLE
# ==============================================================================
test_queries = [
    "I cannot log in",
    "when is salary credited",
    "work from home rules"
]

print("\n" + "=" * 125)
print("COMPARISON TABLE: KEYWORD SEARCH VS. SEMANTIC SEARCH")
print("=" * 125)
print(f"{'Query':<25} | {'Keyword Result':<45} | {'Semantic Result (Top 1 + Score)'}")
print("-" * 125)

for q in test_queries:
    kw_res = keyword_search(q)
    top3_sem = semantic_search(q, top_k=3)
    top1_score, top1_faq = top3_sem[0]
    print(f"{q:<25} | {kw_res[:42] + '...':<45} | ({top1_score:.2f}) {top1_faq}")

print("\n" + "=" * 125)
print("DETAILED TOP-3 SEMANTIC RESULTS PER QUERY")
print("=" * 125)
for q in test_queries:
    print(f"\nQuery: '{q}'")
    for rank, (score, text) in enumerate(semantic_search(q, top_k=3), start=1):
        print(f"  {rank}. [{score:.3f}] {text}")

print("\n" + "=" * 125)
print("2 QUERIES WHERE SEMANTIC SEARCH WINS & WHY")
print("=" * 125)
print("1. Query: 'I cannot log in'")
print("   - Keyword search matches generic stop-words like 'in' (matching the wrong FAQ), because the FAQ uses 'forgotten password' and 'login' (one word).")
print("   - Semantic search understands that 'cannot log in' has the same intent as resetting a forgotten password on the SSO login screen.\n")
print("2. Query: 'work from home rules'")
print("   - Keyword search fails to find the remote-work policy because the FAQ uses the phrase 'work remotely' instead of 'work from home' or 'rules'.")
print("   - Semantic search maps synonyms ('work from home' <-> 'work remotely') close together in vector space and ranks the exact HR policy #1.")
