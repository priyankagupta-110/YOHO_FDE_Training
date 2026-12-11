from rapidfuzz import fuzz

# 1. Create 20 customer records (14 unique + 6 near-duplicates)
records = [
    # 6 Base records
    "Arun Kumar",          # Index 0
    "Priya Sharma",        # Index 1
    "Rahul Verma",         # Index 2
    "Sneha Reddy",         # Index 3
    "Vikram Singh",        # Index 4
    "Ananya Nair",         # Index 5
    
    # 6 Near-duplicates (forming 6 true duplicate pairs with indices 0-5)
    "Arun Kumar.",         # Index 6  -> Matches 0 (Score ~95)
    "Priya S. Sharma",     # Index 7  -> Matches 1 (Score ~89)
    "Rahul Varma",         # Index 8  -> Matches 2 (Score ~91)
    "Sneha K. Reddy",      # Index 9  -> Matches 3 (Score ~84)
    "Vikramjit Singh",     # Index 10 -> Matches 4 (Score ~89)
    "Ananya K Nair",       # Index 11 -> Matches 5 (Score ~92)
    
    # 8 Distinct records
    "Arunima Kumari",      # Index 12 -> Similar to Arun Kumar (~83)
    "Priyanka Sharma",     # Index 13 -> Similar to Priya Sharma (~89)
    "Rohit Verma",         # Index 14 -> Similar to Rahul Verma (~82)
    "Snehith Reddi",       # Index 15 -> Similar to Sneha Reddy (~83)
    "Deepak Joshi",        # Index 16
    "Kavita Menon",        # Index 17
    "Suresh Babu",         # Index 18
    "Meera Krishnan"       # Index 19
]

true_duplicates = {
    (0, 6), (1, 7), (2, 8), (3, 9), (4, 10), (5, 11)
}

pair_scores = []
n = len(records)
for i in range(n):
    for j in range(i + 1, n):
        score = fuzz.ratio(records[i], records[j])
        pair_scores.append(((i, j), score))

thresholds = [80, 85, 90]

for thresh in thresholds:
    predicted_duplicates = {pair for pair, score in pair_scores if score >= thresh}
    tp = len(predicted_duplicates.intersection(true_duplicates))
    fp = len(predicted_duplicates - true_duplicates)
    fn = len(true_duplicates - predicted_duplicates)
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    
    print(f"Threshold {thresh}: precision {precision:.2f}, recall {recall:.2f}")
