
# Task 4: Manager and Decorator
# Concepts: Inheritance, super(), Method
# Overriding and Decorators


# Create a decorator function
def log_call(func):

    # Wrapper function adds extra functionality
    def wrapper(*args, **kwargs):

        # Print a message before executing the method
        print("Calling get_details")

        # Call the original function
        result = func(*args, **kwargs)

        # Return the original function's result
        return result

    # Return the wrapper function
    return wrapper


# Parent class: Employee
class Employee:

    # Constructor to initialize employee details
    def __init__(self, name, salary):

        self.name = name
        self.salary = salary

    # Method to display employee details
    def get_details(self):
        return f"{self.name} - {self.salary}"


# Child class: Manager inherits from Employee
class Manager(Employee):

    # Constructor of Manager class
    def __init__(self, name, salary, team_size):

        # Call the parent class constructor
        # This initializes name and salary
        super().__init__(name, salary)

        # Initialize the additional team_size attribute
        self.team_size = team_size

    # Override the parent class method
    # Apply the decorator to this method
    @log_call
    def get_details(self):

        # Return manager details including team size
        return (
            f"{self.name} - {self.salary} "
            f"- Team Size: {self.team_size}"
        )


# Create a Manager object for Divya
manager1 = Manager("Divya", 75000, 5)

# Call get_details() and print the result
print(manager1.get_details())
