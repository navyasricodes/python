#10.swapping a numbers without using a temporary varisble
a = int(input("Enter a number::"))
b = int(input("Enter b number::"))
a = a+b
b = a-b
a = a-b
print("a=",a)
print("b=",b)