import pandas as pd

# 1. Load orders.csv
df = pd.read_csv("Week_01/Day_03/orders.csv")

# 2. Check missing values in 'amount' and count duplicate rows
missing_amount = df["amount"].isna().sum()
duplicate_rows = df.duplicated().sum()
print(f"Missing: amount {missing_amount} | Duplicates: {duplicate_rows}")

# 3. Remove duplicate rows FIRST, then fill the missing amount with the median
df = df.drop_duplicates()

median_amount = df["amount"].median()
df["amount"] = df["amount"].fillna(median_amount)
print(f"Median used: {median_amount}")

# 4. Make sure 'amount' is numeric and 'order_id' is a string
df["amount"] = pd.to_numeric(df["amount"]).astype(int)
df["order_id"] = df["order_id"].astype(str)

# 5. Group by customer_id to calculate total spend and total order count
summary = df.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)
print(summary)
