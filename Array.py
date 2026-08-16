from array import *
arr=array('i',[])
val=int(input("Enter the length of the array"))
for i in range(val):
    x=int(input("Enter the value"))
    arr.append(x)
print(arr)