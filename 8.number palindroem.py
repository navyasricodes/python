num = int(input("Enter a number::"))
reverse = " "
while(num>0):
    digit = num%10
    reverse +=str(digit)
    num = num//10
print(reverse)

