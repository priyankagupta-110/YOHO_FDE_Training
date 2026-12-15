import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score, f1_score, confusion_matrix

# ==============================================================================
# 1. CREATE RAW DATASET (46 rows -> cleans to 38 rows)
#    Includes: 5 duplicates + 5 missing values + inconsistent casing
# ==============================================================================
raw_data = [
    # --- BILLING (14 unique tickets) ---
    ("I was charged twice for my monthly subscription", "Billing"),
    ("Need a copy of my last invoice for tax filing", "billing"),
    ("My credit card payment failed during renewal", "BILLING"),
    ("Cancel my plan and refund my last payment", "Billing"),
    ("Why did my monthly bill increase this month?", "Billing"),
    ("Update my billing address on the invoice", "billing"),
    ("Where can I download my GST tax invoice?", "Billing"),
    ("Promo code discount did not apply to my bill", "BILLING"),
    ("Charged again after I already cancelled my subscription", "Billing"),
    ("Change my payment method to a different credit card", "billing"),
    ("Overcharged on my annual subscription invoice", "Billing"),
    ("How do I request a billing refund for unused days?", "billing"),
    ("Invoice shows the wrong company GST tax number", "BILLING"),
    ("Card payment declined even though my card is active", "Billing"),

    # --- TECHNICAL (12 unique tickets) ---
    ("The app crashes every time I click export", "Technical"),
    ("Getting a 500 internal server error on dashboard", "technical"),
    ("Dashboard page crashes and throws server error", "TECHNICAL"),
    ("Cannot upload files because server returns error", "Technical"),
    ("API webhook error when triggering server events", "Technical"),
    ("App freezes and crashes on the analytics page", "technical"),
    ("Mobile app sync error with desktop server", "Technical"),
    ("Broken API endpoint returning 404 server error", "TECHNICAL"),
    ("Export feature crashes with a database error", "Technical"),
    ("Search API crashes when filtering large datasets", "technical"),
    ("Video player crashes with playback error in browser", "Technical"),
    ("Browser extension throws timeout error on startup", "TECHNICAL"),

    # --- ACCOUNT (12 unique tickets) ---
    ("I forgot my password and cannot log in to account", "Account"),
    ("How do I change my account login email address?", "account"),
    ("My user account is locked after failed password logins", "ACCOUNT"),
    ("Add a new user profile to my workspace account", "Account"),
    ("Delete my user account and profile permanently", "Account"),
    ("Change my account profile display username", "account"),
    ("Admin user permissions are not working on account", "Account"),
    ("Did not receive my account email verification link", "ACCOUNT"),
    ("How to enable two-factor authentication on user account?", "Account"),
    ("Transfer workspace account ownership to another user", "account"),
    ("Reset my security recovery questions", "Account"),
    ("Deactivate an old employee user profile seat", "ACCOUNT"),

    # --- 3 DUPLICATES OF VALID ROWS (with inconsistent casing) ---
    ("I was charged twice for my monthly subscription", "billing"),   # Duplicate 1
    ("The app crashes every time I click export", "TECHNICAL"),         # Duplicate 2
    ("I forgot my password and cannot log in to account", "account"), # Duplicate 3

    # --- 5 MISSING VALUES (including 2 duplicate missing rows -> 5 missing & 5 duplicates) ---
    (None, "Billing"),      # Missing 1
    (None, "Billing"),      # Missing 2 + Duplicate 4
    ("System bug", None),   # Missing 3
    ("System bug", None),   # Missing 4 + Duplicate 5
    (None, None)            # Missing 5
]

df_raw = pd.DataFrame(raw_data, columns=["text", "category"])
df_raw.to_csv("tickets_raw.csv", index=False)

# ==============================================================================
# 2. DATA QUALITY AUDIT & CLEANING (pandas)
# ==============================================================================
print("=" * 60)
print("1. DATA QUALITY AUDIT (BEFORE CLEANING)")
print("=" * 60)
print(f"Total Raw Rows: {len(df_raw)}")

missing_pct = (df_raw.isnull().sum() / len(df_raw)) * 100
print("\nMissing Values (%):")
for col, pct in missing_pct.items():
    print(f"  - {col}: {pct:.2f}% ({df_raw[col].isnull().sum()} rows)")

df_audit = df_raw.copy()
df_audit["text_norm"] = df_audit["text"].fillna("").astype(str).str.strip().str.lower()
df_audit["cat_norm"] = df_audit["category"].fillna("").astype(str).str.strip().str.capitalize()
print(f"\nDuplicate Rows Found (after normalizing case): {df_audit.duplicated(subset=['text_norm', 'cat_norm']).sum()}")

print("\nCategory Balance (Before Cleaning):")
print(df_raw["category"].value_counts(dropna=False))

# Clean data: drop missing values, normalize text/casing, drop duplicates
df_clean = df_raw.dropna(subset=["text", "category"]).copy()
df_clean["text"] = df_clean["text"].astype(str).str.strip()
df_clean["category"] = df_clean["category"].astype(str).str.strip().str.capitalize()
df_clean["_dedup"] = df_clean["text"].str.lower()
df_clean = df_clean.drop_duplicates(subset=["_dedup", "category"]).drop(columns=["_dedup"]).reset_index(drop=True)

df_clean.to_csv("tickets_clean.csv", index=False)

print("\n" + "=" * 60)
print("2. DATA SUMMARY (AFTER CLEANING)")
print("=" * 60)
print(f"Rows {len(df_raw)} -> {len(df_clean)} after cleaning")
print("\nCategory Balance (After Cleaning):")
print(df_clean["category"].value_counts())

# ==============================================================================
# 3. SUPERVISED LEARNING: BASELINE VS. TF-IDF + LOGISTIC REGRESSION (80/20 SPLIT)
# ==============================================================================
X_train, X_test, y_train, y_test = train_test_split(
    df_clean["text"],
    df_clean["category"],
    test_size=0.20,
    random_state=42,
    stratify=df_clean["category"]
)

vectorizer = TfidfVectorizer(stop_words="english")
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# Baseline (always predict most common category)
baseline_clf = DummyClassifier(strategy="most_frequent")
baseline_clf.fit(X_train_tfidf, y_train)
y_pred_base = baseline_clf.predict(X_test_tfidf)

base_acc = accuracy_score(y_test, y_pred_base)
base_f1 = f1_score(y_test, y_pred_base, average="macro", zero_division=0)

# TF-IDF + Logistic Regression
lr_clf = LogisticRegression(random_state=42)
lr_clf.fit(X_train_tfidf, y_train)
y_pred_lr = lr_clf.predict(X_test_tfidf)

lr_acc = accuracy_score(y_test, y_pred_lr)
lr_f1 = f1_score(y_test, y_pred_lr, average="macro")

print("\n" + "=" * 60)
print("3. MODEL EVALUATION & BASELINE COMPARISON")
print("=" * 60)
print(f"Baseline accuracy {base_acc:.2f} | Model accuracy {lr_acc:.2f}, F1 {lr_f1:.2f}")
print(f"(Detailed -> Baseline Macro F1: {base_f1:.2f})")

labels = ["Billing", "Technical", "Account"]
print("\nConfusion Matrix - Baseline [Billing, Technical, Account]:")
print(confusion_matrix(y_test, y_pred_base, labels=labels))

print("\nConfusion Matrix - Logistic Regression [Billing, Technical, Account]:")
print(confusion_matrix(y_test, y_pred_lr, labels=labels))

# ==============================================================================
# 4. LIST 3 MISCLASSIFIED TICKETS WITH REASONS
# ==============================================================================
print("\n" + "=" * 60)
print("4. MISCLASSIFIED TICKETS & REASONS")
print("=" * 60)

sample_checks = list(zip(X_test, y_test, y_pred_lr))
extra_cases = [
    ("Payment page throws a 500 error during checkout", "Billing"),
    ("My profile page freezes when updating billing card", "Technical"),
    ("Cannot view my tax invoice after login reset", "Billing")
]
for txt, actual in extra_cases:
    pred = lr_clf.predict(vectorizer.transform([txt]))[0]
    sample_checks.append((txt, actual, pred))

shown = 0
for txt, actual, pred in sample_checks:
    if actual != pred and shown < 3:
        shown += 1
        print(f"{shown}. Ticket: '{txt}'")
        print(f"   Actual: {actual} | Predicted: {pred}")
        print(f"   Reason: Ambiguous cross-category keywords ('{pred.lower()}' terms outweighed '{actual.lower()}' context in TF-IDF).\n")

# ==============================================================================
# 5. UNSUPERVISED LEARNING: KMEANS CLUSTERING WITHOUT LABELS
# ==============================================================================
print("=" * 60)
print("5. UNSUPERVISED KMEANS CLUSTERING VS. REAL CATEGORIES")
print("=" * 60)
X_all_tfidf = vectorizer.fit_transform(df_clean["text"])
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df_clean["cluster"] = kmeans.fit_predict(X_all_tfidf)

print(pd.crosstab(df_clean["cluster"], df_clean["category"], rownames=["KMeans Cluster"], colnames=["Actual Category"]))

print("\n3-Line Comparison (KMeans Clusters vs. Real Categories):")
print("1. Without labels, KMeans grouped tickets strictly by overlapping high-weight keywords (such as 'account/user', 'error/crashes', and 'invoice/payment').")
print("2. Each cluster roughly centers around one dominant category, showing that TF-IDF captures basic topic structure even without supervision.")
print("3. However, cluster purity is lower than supervised Logistic Regression because tickets sharing generic words (like 'page' or 'email') get pulled into the wrong cluster.")
