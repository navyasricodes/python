n = 2
while n <= 10:
    i = 2
    while i < n:
        if n % i == 0:
            break
        i = i + 1
    if i == n:
        print(n)
    n = n + 1