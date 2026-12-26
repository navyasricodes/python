i=1
while i<=4:
    j=1
    while j<=4:
      print("#", end=" ")
      j=j+1
    print()
    i=i+1
    #type-2
i=1
while i<=4:
  j=1
  while j<=i:
    print("#",end=" ")
    j=j+1
  print()
  i=i+1

  #Type-3
  for i in range(4):
    for j in range(4):
      if j<=i:
        print("#",end=" ")
      print()
    
