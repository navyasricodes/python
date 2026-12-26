from  array import *

arr=array('i',[10,20,30,40,50,60,70,80])
rev=array('i',[])
for i in range(len(arr)-1,-1,-1):
    rev.append(arr[i])
print("array is: ",arr)
print("reverse array is: ",rev)