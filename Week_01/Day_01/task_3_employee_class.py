
# Task 3: Employee Class
# Concepts: Class, Object, __init__, self,
#           Methods and @property


# Create an Employee class
class Employee:

    # Constructor: Initializes employee information
    def __init__(self, name, salary):

        # Store employee name
        self.name = name

        # Store employee salary
        self.salary = salary

    # Method to return employee details
    def get_details(self):
        return f"{self.name} - {self.salary}"

    # Property to calculate annual salary
    @property
    def annual_salary(self):

        # Calculate yearly salary (monthly salary * 12)
        return self.salary * 12


# Create the first employee object
employee1 = Employee("Arun", 30000)

# Create the second employee object
employee2 = Employee("Priya", 45000)


# Display Arun's details
print(employee1.get_details())

# Display Arun's annual salary
print(f"Arun annual salary: {employee1.annual_salary}")


# Display Priya's details
print(employee2.get_details())

# Display Priya's annual salary
print(f"Priya annual salary: {employee2.annual_salary}")
