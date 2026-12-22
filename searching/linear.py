arr=[10,20,30,20,11,50,40]
key=500
found=False
for i in range(len(arr)):
    if arr[i]==key:
        print("element fount at ",i)
        found=True
        break

if found==False:
    print("Not found")
