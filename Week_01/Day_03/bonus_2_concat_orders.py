import pandas as pd

# 1. Load and clean Month 1 orders (orders.csv)
month1_orders = pd.read_csv("Week_01/Day_03/orders.csv").drop_duplicates()
month1_orders["amount"] = month1_orders["amount"].fillna(month1_orders["amount"].median()).astype(int)
month1_orders["order_id"] = month1_orders["order_id"].astype(str)

# 2. Create Month 2 orders (simulating a second monthly CSV file)
month2_orders = pd.DataFrame({
    "order_id": ["6"
                 , "7"]
    , "customer_id": [101
                      , 105]
    , "amount": [400
                 , 850]
})

# 3. Stack both monthly tables vertically using pd.concat()
# ignore_index=True resets row numbers cleanly from 0 to 6
all_orders = pd.concat([month1_orders
                        , month2_orders], ignore_index=True)

print("--- Combined Monthly Orders ---")
print(all_orders)

# 4. Repeat the GroupBy summary across the combined dataset
summary = all_orders.groupby("customer_id").agg(
    total=("amount", "sum"),
    orders=("order_id", "count")
)

print("\n--- Combined Customer Summary ---")
print(summary)
