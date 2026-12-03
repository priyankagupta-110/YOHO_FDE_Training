import numpy as np

# 1. Create a 1-D array of 24 numbers (0 to 23) and reshape it into 2 x 3 x 4
# Think of (2, 3, 4) as: 2 tables, each having 3 rows and 4 columns
arr_3d = np.arange(24).reshape(2, 3, 4)

print("Full 3D array shape:", arr_3d.shape)

# 2. Loop along axis 0 (the 2 tables) and print the shape of each slice
for i in range(arr_3d.shape[0]):
    print(f"Slice {i} shape along axis 0:", arr_3d[i].shape)
