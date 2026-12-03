import numpy as np

# 1. Create a 2D NumPy array (4 rows = students, 3 columns = subjects)
marks = np.array([
    [70, 80, 90]   # Student 1 marks across 3 subjects
    , [60, 75, 85] # Student 2 marks across 3 subjects
    , [88, 92, 79] # Student 3 marks across 3 subjects
    , [55, 65, 70] # Student 4 marks across 3 subjects
])

# Print the basic properties of the array
print("Shape:", marks.shape)   # Output: (4, 3) -> 4 rows, 3 columns
print("Dtype:", marks.dtype)   # Output: int64 -> Data type of numbers
print("Size:", marks.size)     # Output: 12 -> Total number of elements (4 x 3)

# 2. Slice the first two students (rows 0 and 1) and the last subject (column 2)
# Syntax: array[row_start:row_end, column_index]
sliced = marks[0:2, 2]
print("First 2 students, last subject:", sliced)  # Output: [90 85]

# 3. Compute student averages and subject averages
# axis=1 calculates horizontally across each row (one average per student)
student_avg = np.round(np.mean(marks, axis=1), 2)

# axis=0 calculates vertically down each column (one average per subject)
subject_avg = np.round(np.mean(marks, axis=0), 2)

print("Student averages:", student_avg)  # Output: [80.   73.33 86.33 63.33]
print("Subject averages:", subject_avg)  # Output: [68.25 78.   81.  ]

# 4. Broadcasting: Add 5 grace marks to every single value automatically
grace_marks = marks + 5
print("Marks after +5 grace:\n", grace_marks)

# 5. Dot product: Multiply each subject by its weight and sum them per student
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(marks, weights)
print("Weighted scores:", weighted_scores)  # Output: [81.  74.5 85.6 64. ]

# 6. Create numbers from 0 to 11 using np.arange(12) and reshape into 3 rows x 4 columns
reshaped_array = np.arange(12).reshape(3, 4)
print("Reshaped 3x4 array:\n", reshaped_array)
