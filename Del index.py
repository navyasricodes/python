from array import *
arr=array('i',[12,23,45,67,87])
new_arr=array('i',[])
for i in range(len(arr)):
    if i!=2:
        new_arr.append(arr[i])
print("array is: ",arr)
print("After deleting array is: ",new_arr)
