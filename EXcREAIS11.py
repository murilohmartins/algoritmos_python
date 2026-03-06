def division(x,y):
    return x/y
try:
    result=0
    n = int(input('enter n'))
    if n<=0:
        print('be sure to enter a number grater than 0')
    else:
        for i in range (1,n+1):
            result = result+division(i,n-i+1)
        print(result)
except ValueError:
    print('enter a number greater than 0')