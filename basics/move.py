# Q3. Move all zeros to the end of an array.

arr = [0, 1, 0, 3, 12]
result = []

for i in arr:
    if i != 0:
        result.append(i)

for i in arr:
    if i == 0:
        result.append(i)

print(result)