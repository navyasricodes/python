i=2
count=0
while i*i<=100:
    square=i*i
    if square%2==0:
        print(square)
        count=count+1
    i=i+1
print("count=",count)
