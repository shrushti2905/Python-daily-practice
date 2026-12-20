import numpy as np

arr = np.array([10, 20, 10, 30, 20, 40, 10, 30])

unique, count = np.unique(arr, return_counts=True)

print("Unique Elements:", unique)
print("Frequency:", count)