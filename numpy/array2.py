# Q2. Create a 2D array and print its dimensions, shape, size and data type.

import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6]])

print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data Type:", arr.dtype)