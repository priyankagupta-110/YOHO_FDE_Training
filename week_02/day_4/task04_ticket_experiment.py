from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split

# 1. Create 40 support tickets (~13 Billing, ~13 Technical, ~14 Account)
tickets = [
    # Billing (13)
    ("I was charged twice on my credit card this month", "Billing"),
    ("Where can I download my latest tax invoice?", "Billing"),
    ("Need a refund for the cancelled subscription", "Billing"),
    ("My payment failed but money was deducted", "Billing"),
    ("How do I update my billing address and card details?", "Billing"),
    ("Why did my monthly subscription price increase?", "Billing"),
    ("Please send the receipt for order #4512", "Billing"),
    ("I want to downgrade my plan before the next billing cycle", "Billing"),
    ("Promo code discount was not applied to my bill", "Billing"),
    ("Charged after I already cancelled my membership", "Billing"),
    ("Can I pay via bank transfer instead of credit card?", "Billing"),
    ("Overcharged for extra user seats on my invoice", "Billing"),
    ("Need an itemized statement for last quarter payments", "Billing"),
    # Technical (13)
    ("The mobile app crashes every time I open settings", "Technical"),
    ("Getting a 500 internal server error on the dashboard", "Technical"),
    ("File upload fails when attaching PDFs larger than 5MB", "Technical"),
    ("API webhook is timing out and not sending events", "Technical"),
    ("Screen freezes when exporting the analytics report", "Technical"),
    ("Search bar returns blank page on Safari browser", "Technical"),
    ("Push notifications are delayed by several hours", "Technical"),
    ("Database sync stuck at 99 percent for two days", "Technical"),
    ("Video playback is lagging and audio is out of sync", "Technical"),
    ("Dark mode UI overlaps with the navigation menu", "Technical"),
    ("Integration with Slack stopped posting alerts", "Technical"),
    ("SSL certificate warning appears when loading portal", "Technical"),
    ("App consumes too much battery in the background", "Technical"),
    # Account (14)
    ("I forgot my password and the reset link expired", "Account"),
    ("How do I enable two-factor authentication on my profile?", "Account"),
    ("Please change the email address linked to my account", "Account"),
    ("My account got locked after too many login attempts", "Account"),
    ("How can I add a new team member as an admin?", "Account"),
    ("I want to permanently delete my user profile and data", "Account"),
    ("Unable to verify my phone number during sign up", "Account"),
    ("Change my account username and display picture", "Account"),
    ("Transfer account ownership to another colleague", "Account"),
    ("Why was my user access deactivated yesterday?", "Account"),
    ("Merge my two personal accounts into one login", "Account"),
    ("Update my notification preferences in account settings", "Account"),
    ("Cannot sign in using Google SSO button", "Account"),
    ("Need to reset security questions for my login", "Account"),
]

texts = [t[0] for t in tickets]
labels = [t[1] for t in tickets]

# 2. Split 30 train / 10 test
X_train, X_test, y_train, y_test = train_test_split(
    texts, labels, test_size=10, random_state=42, stratify=labels
)

classes = ["Account", "Billing", "Technical"]

# --- Model A: Keyword-Rule Baseline ---
def keyword_classifier(text):
    text_lower = text.lower()
    if any(w in text_lower for w in ["bill", "invoice", "charge", "charged", "refund", "payment", "pay", "price"]):
        return "Billing"
    elif any(w in text_lower for w in ["crash", "error", "bug", "server", "api", "sync", "fails", "lagging", "ssl"]):
        return "Technical"
    else:
        return "Account"

rule_preds = [keyword_classifier(t) for t in X_test]
rule_acc = accuracy_score(y_test, rule_preds)

# --- Model B: TF-IDF + Logistic Regression ---
vectorizer = TfidfVectorizer(stop_words="english")
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

clf_tfidf = LogisticRegression(random_state=42)
clf_tfidf.fit(X_train_tfidf, y_train)
tfidf_preds = clf_tfidf.predict(X_test_tfidf)
tfidf_acc = accuracy_score(y_test, tfidf_preds)

# --- Model C (Bonus): Sentence Embeddings + Logistic Regression ---
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
X_train_emb = embed_model.encode(X_train)
X_test_emb = embed_model.encode(X_test)

clf_emb = LogisticRegression(random_state=42)
clf_emb.fit(X_train_emb, y_train)
emb_preds = clf_emb.predict(X_test_emb)
emb_acc = accuracy_score(y_test, emb_preds)

# --- Summary Comparison ---
print("=== Model Accuracy Comparison ===")
print(f"1. Keyword-Rule Baseline:              {rule_acc:.2f}")
print(f"2. TF-IDF + Logistic Regression:       {tfidf_acc:.2f}")
print(f"3. Sentence Embeddings + LogReg:       {emb_acc:.2f}")

print("\n=== Sentence Embeddings Confusion Matrix [Account, Billing, Technical] ===")
print(confusion_matrix(y_test, emb_preds, labels=classes))

print("\nMisclassified Tickets (Sentence Embeddings):")
misclassified = False
for text, actual, pred in zip(X_test, y_test, emb_preds):
    if actual != pred:
        misclassified = True
        print(f" - Ticket: '{text}' | Actual: {actual} | Predicted: {pred}")
if not misclassified:
    print(" - None! 100% accuracy on the test set.")
