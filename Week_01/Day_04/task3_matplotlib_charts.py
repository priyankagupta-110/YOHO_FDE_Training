import pandas as pd
import matplotlib.pyplot as plt

# Load employees.csv
df = pd.read_csv("employees.csv")

# 1. Bar Chart: Average Salary per Department
avg_salary = df.groupby("department")["salary"].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(avg_salary.index, avg_salary.values, color="skyblue", edgecolor="black")
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, yval, f"{yval:.0f}", ha="center", va="bottom")
plt.tight_layout()
plt.savefig("1_avg_salary_bar.png")
plt.close()

# 2. Histogram: Salaries with 5 bins
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, color="lightgreen", edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("2_salary_histogram.png")
plt.close()

# 3. Scatter Plot: ID vs Salary coloured by Department
plt.figure(figsize=(8, 5))
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept, s=60)
plt.title("Employee ID vs Salary by Department")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend(title="Department")
plt.tight_layout()
plt.savefig("3_id_vs_salary_scatter.png")
plt.close()

# 4. Line Chart: Monthly Sales with Markers
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
monthly_sales = [12, 15, 14, 18, 22, 25]
plt.figure(figsize=(8, 5))
plt.plot(months, monthly_sales, marker="o", linestyle="-", color="orange", label="Sales")
plt.title("Monthly Sales (Jan to Jun)")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("4_monthly_sales_line.png")
plt.close()

# Bonus Challenge: All 4 charts in a 2x2 subplot figure
fig, axs = plt.subplots(2, 2, figsize=(12, 9))

axs[0, 0].bar(avg_salary.index, avg_salary.values, color="skyblue", edgecolor="black")
axs[0, 0].set_title("Average Salary per Department")
axs[0, 0].set_xlabel("Department")
axs[0, 0].set_ylabel("Average Salary")

axs[0, 1].hist(df["salary"], bins=5, color="lightgreen", edgecolor="black")
axs[0, 1].set_title("Salary Distribution")
axs[0, 1].set_xlabel("Salary")
axs[0, 1].set_ylabel("Frequency")

for dept, group in df.groupby("department"):
    axs[1, 0].scatter(group["id"], group["salary"], label=dept)
axs[1, 0].set_title("ID vs Salary by Department")
axs[1, 0].set_xlabel("Employee ID")
axs[1, 0].set_ylabel("Salary")
axs[1, 0].legend()

axs[1, 1].plot(months, monthly_sales, marker="o", color="orange")
axs[1, 1].set_title("Monthly Sales (Jan - Jun)")
axs[1, 1].set_xlabel("Month")
axs[1, 1].set_ylabel("Sales")

plt.tight_layout()
plt.savefig("bonus_all_charts.png")
plt.close()

print("All 5 PNG charts saved successfully!")
