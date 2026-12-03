
# List of customers with their electricity usage in units
customers = [
    {"name": "Arun", "units": 80},
    {"name": "Priya", "units": 150},
    {"name": "Rahul", "units": 250},
    {"name": "Divya", "units": 320}
]


# Function to calculate the electricity bill
# Default rate is 5 per unit
def calculate_bill(units, rate=5):
    return units * rate


# Process each customer using a for loop
for customer in customers:

    # Get customer name and electricity units
    name = customer["name"]
    units = customer["units"]

    # Calculate bill using the default rate
    bill = calculate_bill(units)

    # Print customer name and bill amount
    print(f"{name} - {bill}")


# Calculate Divya's bill again with a different rate
# Here, rate=6 overrides the default rate of 5
divya_bill = calculate_bill(320, rate=6)

print(f"Divya (rate 6) - {divya_bill}")
