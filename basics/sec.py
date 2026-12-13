# Q2. Find the second largest element in an array.

arr = [10, 20, 5, 8, 30]

largest = arr[0]
second = arr[0]

for i in arr:
    if i > largest:
        second = largest
        largest = i
    elif i > second and i != largest:
        second = i

print("Second Largest:", second)