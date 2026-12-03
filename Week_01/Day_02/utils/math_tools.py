def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


def average(numbers):
    """Returns the average of a list of numbers."""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


# Bonus Challenge:
# Runs only when math_tools.py is executed directly, not when imported.
if __name__ == "__main__":
    print("Running math_tools directly:")
    print("Add 5 + 3 =", add(5, 3))
    print("Average of =", average())
