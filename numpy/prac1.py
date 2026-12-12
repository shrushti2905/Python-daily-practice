# Q2. Create an array from 1 to 20 and display even numbers.

import numpy as np

a = np.arange(1, 21)

print(a[a % 2 == 0])