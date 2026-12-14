from typing import List

def insertZeroAfterEveryElement(arr: List[int]) -> List[int]:
    result = []
    n = len(arr)

    for i in range((n+1)//2):
        result.append(arr[i])

        if len(result) < n:
            result.append(0)

    return result

arr = [10, 2, 1]

print(insertZeroAfterEveryElement(arr))