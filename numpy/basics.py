import numpy as np

# create 1D array
marks=np.array([1,2,3,4,5])
print(marks)

# create 2D array
marks=np.array([
    [12,13,22,45],
    [90,77,56,54],
    [23,23,33,45],
    [21,12,34,12]
    ])
print(marks)

# properties
print("Dimensions: ",marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

# array function
print(np.zeros((3,3)))
print(np.ones((2,4)))
print(np.arange(1,11))
print(np.linspace(0,100,5))

# indexing and slicing
print(marks[0])
print(marks[:,1]) #column
print(marks[1,2])
print(marks[0:2,:])

# mathematical operations
print(marks+5)
print(marks*2)
print(marks-10)
print(marks//2)

# aggregation functions
print(marks.sum())
print(marks.min())
print(marks.mean())
print(marks.max())

# axis operation
print(marks.mean(axis=0)) # subject-wise avg
print(marks.mean(axis=1)) # row-wise operation