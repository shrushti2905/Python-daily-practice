arr=[10,20,30,40,42,45]
key=499
low=0
high=len(arr)-1

while low<=high:
    mid=(low+high)//2

    if key==arr[mid]:
        print("element found at index ",mid)
        break

    elif key>arr[mid]:
        low=mid+1

    elif key<arr[mid]:
        high=mid-1

else:
    print("not found")