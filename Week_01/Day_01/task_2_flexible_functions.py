
# Task 2: Flexible Functions
# Concepts: *args, **kwargs, for loop, .items()



# Function using *args
# *args allows us to pass any number of positional arguments
def total_marks(*args):

    # Calculate the total of all marks
    total = sum(args)

    # Return the calculated total
    return total


# Call the function with three marks
result1 = total_marks(80, 70, 90)
print(result1)

# Call the function with two marks
result2 = total_marks(55, 65)
print(result2)


# Function using **kwargs
# **kwargs allows us to pass multiple keyword arguments
def show_profile(**kwargs):

    # Loop through each key and value in the dictionary
    for key, value in kwargs.items():

        # Display each profile detail
        print(f"{key}: {value}")


# Call the function with profile information
show_profile(name="Arun", age=25, city="Chennai")
