# Q10. Calculate total and average marks of 5 students.
# Also find highest marks in each subject.

import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [90, 95, 80],
    [65, 70, 75],
    [85, 90, 95]
])

total = np.sum(marks, axis=1)
average = np.mean(marks, axis=1)
highest = np.max(marks, axis=0)

print("Total Marks:", total)
print("Average Marks:", average)
print("Highest in Each Subject:", highest)

print("Topper:", np.argmax(total) + 1)