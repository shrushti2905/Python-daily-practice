def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high

    while i<j:
        while i<=arr[high] and arr[i]<=pivot:
            i+=1

        while arr[j]>pivot:
            j-=1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]

    arr[low],arr[j]=arr[j],arr[low]
    return j

def quick_sort(arr,low,high):
    if low<high:
        pi=partition(arr,low,high)

        quick_sort(arr,low,pi-1)
        quick_sort(arr,pi+1,high)


arr=[10,20,30,20,22,90,80]
quick_sort(arr,0,len(arr)-1)

print(arr)