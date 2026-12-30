import mongomock

# Uses mongomock to run authentic pymongo operations in-memory without a separate MongoDB server
client = mongomock.MongoClient()
db = client["company_db"]

# Seed departments collection for the $lookup join
db.departments.insert_many([
    {"dept_code": "ENG", "dept_name": "Engineering", "floor": 3},
    {"dept_code": "HR", "dept_name": "Human Resources", "floor": 1}
])

# 1. Insert 5 employee documents using insert_many
employees = [
    {"name": "Arun", "dept_code": "ENG", "salary": 80000},
    {"name": "Priya", "dept_code": "ENG", "salary": 90000},
    {"name": "Rahul", "dept_code": "ENG", "salary": 70000},
    {"name": "Sneha", "dept_code": "HR", "salary": 60000},
    {"name": "Vikram", "dept_code": "HR", "salary": 65000}
]
db.employees.insert_many(employees)
print("1. Inserted 5 employee documents.\n")

# 2. Use find() to get employees of one department & update_one() to change a salary
print("2. Engineering Department Employees:")
for emp in db.employees.find({"dept_code": "ENG"}, {"_id": 0}):
    print(emp)

db.employees.update_one({"name": "Arun"}, {"$set": {"salary": 85000}})
print("Updated Arun's salary to 85000.\n")

# 3. Aggregation pipeline with $match and $group to get average salary per department
print("3. Average Salary per Department (for salaries > 50,000):")
avg_pipeline = [
    {"$match": {"salary": {"$gt": 50000}}},
    {"$group": {"_id": "$dept_code", "average_salary": {"$avg": "$salary"}}}
]
for doc in db.employees.aggregate(avg_pipeline):
    print(doc)

# 4. $lookup pipeline joining employees with departments
print("\n4. Employees Joined with Departments ($lookup):")
lookup_pipeline = [
    {
        "$lookup": {
            "from": "departments",
            "localField": "dept_code",
            "foreignField": "dept_code",
            "as": "dept_details"
        }
    },
    {"$project": {"_id": 0, "name": 1, "salary": 1, "dept_details.dept_name": 1}}
]
for doc in db.employees.aggregate(lookup_pipeline):
    print(doc)
