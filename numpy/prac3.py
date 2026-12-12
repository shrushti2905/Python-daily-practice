# Q4. Convert a 1D array into a 3x4 matrix.

import numpy as np

a = np.arange(1, 13)

b = a.reshape(3, 4)

print(b)