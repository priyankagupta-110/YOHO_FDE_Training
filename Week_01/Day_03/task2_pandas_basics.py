import pandas as pd

# 1. Load employees.csv into a Pandas DataFrame (a spreadsheet-like table)
df = pd.read_csv("Week_01/Day_03/employees.csv")

# 2. Inspect the DataFrame using head(), info(), and describe()
print("--- First 5 Rows (head) ---")
print(df.head())

print("\n--- Table Structure & Data Types (info) ---")
df.info()

print("\n--- Summary Statistics (describe) ---")
print(df.describe())

# 3 lines explaining what they show (Requirement #2):
# 1. df.head() displays the first 5 rows so you can quickly preview the data.
# 2. df.info() shows column names, non-null counts, and data types (int64, object).
# 3. df.describe() gives math statistics (count, mean, min, max) for numeric columns.

# 3. Select a single column ('name'), then two columns ('name' and 'salary')
print("\n--- Single Column: name ---")
print(df["name"])

print("\n--- Multiple Columns: name and salary ---")
print(df[["name"
          , "salary"]])

# 4. Use loc[] (label-based) to get Chennai employee names
# Syntax: df.loc[row_condition, "column_name"]
chennai_names = df.loc[df["city"] == "Chennai", "name"]
print("\nChennai:", ", ".join(chennai_names))

# Use iloc[] (index-position based) to slice rows 0-2 and columns 1-2 ('name' and 'department')
print("\n--- Slice using iloc[0:3, 1:3] ---")
print(df.iloc[0:3, 1:3])

# 5. Filter employees with salary > 50000 and IT department employees
high_earners = df[df["salary"] > 50000]
it_employees = df[df["department"] == "IT"]

print(f"\nSalary above 50000: {len(high_earners)} employees")
print("IT department:", ", ".join(it_employees["name"]))
