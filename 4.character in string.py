#4.print each character from given sring
str_1 = input("Enter the string")
for i in range(0,len(str_1)):
    print(str_1[i],sep=' &')

        #(or)

str_1 = input("Enter the string")
for i in str_1:
    print(i,end="%")