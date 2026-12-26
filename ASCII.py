for i in range(4):
    for j in range(4):
        if j<=i:
            print(chr(65+j),end=" ")
        else:
            print(chr(80+j-i-1),end=" ")
    print()


    
for i in range(1,5):
    for j in range(i,5):
        print(j,end=" ")
    print()