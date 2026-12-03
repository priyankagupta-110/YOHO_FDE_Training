import csv
import json

# ---------------------------------------------------------
# 1. Text File Handling (names.txt)
# ---------------------------------------------------------
names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"]

# Write names one per line using 'with open'
with open("names.txt", "w", encoding="utf-8") as file:
    for name in names:
        file.write(name + "\n")

# Read names back with line numbers
with open("names.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        print(f"{line_number}. {line.strip()}")


# ---------------------------------------------------------
# 2. CSV File Handling (students.csv)
# ---------------------------------------------------------
students = [
    {"name": "Arun", "marks": 55},
    {"name": "Priya", "marks": 60},
    {"name": "Rahul", "marks": 72},
    {"name": "Divya", "marks": 88},
    {"name": "Karthik", "marks": 49},
]

# Create students.csv
with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(students)

# Read with csv.DictReader and print students with marks > 60
above_60 = []
with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        if int(row["marks"]) > 60:
            above_60.append(f"{row['name']} {row['marks']}")

print("Above 60:", " | ".join(above_60))


# ---------------------------------------------------------
# 3. JSON File Handling (students.json)
# ---------------------------------------------------------
# Save to students.json with indent=2
with open("students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, indent=2)

# Read back with json.load
with open("students.json", "r", encoding="utf-8") as file:
    loaded_students = json.load(file)


# ---------------------------------------------------------
# 4. Handle Missing File (FileNotFoundError)
# ---------------------------------------------------------
try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("missing.txt -> File not found")
