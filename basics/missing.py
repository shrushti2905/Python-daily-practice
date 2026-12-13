# Q5. Find the missing number from 1 to 6.

arr = [1, 2, 3, 5, 6]

for i in range(1, 7):
    if i not in arr:
        print("Missing Number:", i)