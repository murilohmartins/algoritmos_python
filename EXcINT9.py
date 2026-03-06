try:
    fac= int(input('enter a interger: '))
    result= 1
    if fac <= 0:
        print('the number must be greater than 0')
    else:
        for i in range(0,fac):
            result *= (fac - i)
            print(result)
except ValueError:
    print('enter integer only')
