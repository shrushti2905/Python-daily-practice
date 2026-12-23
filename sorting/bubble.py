# bubble sort

# arr=[10,30,20,33,50,40]

# n=len(arr)

# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j], arr[j+1]=arr[j+1], arr[j]


# print(arr)



def merge_sort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2

    lefthalf=arr[:mid]
    righthalf=arr[mid:]

    sortedleft=merge_sort(lefthalf)
    sortedright=merge_sort(righthalf)