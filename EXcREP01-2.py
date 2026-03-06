try:
    soma= 0
    while True:
        n = int(input('enter n: '))
        if n>=0:
            if n % 2 == 0:
                soma= soma+n
        else:
            print('n is negative')
        if n % 10 == 0:
            print(soma)
            break
except ValueError:
    print('n is negative')