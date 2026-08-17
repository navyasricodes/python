from array import *
arr=array('i',[])
val=int(input("Enter the length of the array"))
for i in range(val):
    x=int(input("Enter the value"))
    arr.append(x)
print(arr)


n=int(input("Enter the searching value "))
k=0
for e in arr:
    if e==n:
        print(k)
        break
    k+=1