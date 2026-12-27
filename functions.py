def add(a1, b1):
  print(a1,b1)
a = int(input("Enter a value"))
b = int(input("Enter b value"))
add(a,b)


def add(a1, b1):
  print(a1+b1)
a = int(input("Enter a value"))
b = int(input("Enter b value"))
add(a,b)


#sum using return function
def add(a1, b1):
  return a1+b1
a = int(input("Enter a value"))
b = int(input("Enter b value"))
ans = add(a,b)
print(ans)


#sub using return function
def sub(a1, b1):
  return a1-b1
a = int(input("Enter a value"))
b = int(input("Enter b value"))
ans = sub(a,b)
print(ans)


#mul using return function
def mul(a1, b1):
  return a1*b1
a = int(input("Enter a value"))
b = int(input("Enter b value"))
ans = mul(a,b)
print(ans)


#div using return function
def div(a1, b1):
  return a1/b1
a = int(input("Enter a value"))
b = int(input("Enter b value"))
ans = div(a,b)
print(ans)


#mod using return function
def mod(a1, b1):
  return a1%b1
a = int(input("Enter a value"))
b = int(input("Enter b value"))
ans = mod(a,b)
print(ans)