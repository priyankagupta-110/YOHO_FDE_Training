import pandas as pd

# 1. Load and clean orders.csv (repeating the cleaning steps from Task 3)
orders = pd.read_csv("Week_01/Day_03/orders.csv")
orders = orders.drop_duplicates()
orders["amount"] = orders["amount"].fillna(orders["amount"].median()).astype(int)
orders["order_id"] = orders["order_id"].astype(str)

# 2. Load customers.csv
customers = pd.read_csv("Week_01/Day_03/customers.csv")

# 3. Inner Join: Keeps only customer_ids that match in BOTH tables (drops customer 104)
inner_join = pd.merge(orders, customers, on="customer_id", how="inner")
print(f"Inner join rows: {len(inner_join)} (customer 104 dropped)")
print(inner_join)

# 4. Left Join from customers: Keeps ALL customers; customers with no orders get NaN in order_id
left_join = pd.merge(customers, orders, on="customer_id", how="left")
no_orders = left_join[left_join["order_id"].isna()]["name"]
print("\nNo orders:", ", ".join(no_orders))

# 5. Outer Join: Keeps ALL rows from both tables to spot unmatched records on either side
outer_join = pd.merge(orders, customers, on="customer_id", how="outer")
order_without_customer = outer_join[outer_join["name"].isna()]["customer_id"]
print("Order without customer: customer_id", ", ".join(order_without_customer.astype(str)))


# - Inner Join: Use when we only want complete matching records from both tables (e.g., valid orders tied to known customers).
# - Left Join: Use when we want to keep every record in your main table (e.g., all customers) even if they have zero orders.
# - Outer Join: Use when auditing data to see every matched record plus unmatched orphan records from both tables.
