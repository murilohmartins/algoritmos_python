def hipotenusa(x):
    for a in range(1, x):
        for b in range(a, x):
            if (a**2) + (b**2) == x*x:
                return True
    return False
n = int(input('digite um numero: '))
for i in range (1,n+1):
    if hipotenusa(i) == True:
        print(i)

