try:
    n = int(input('Enter a natural number: '))
    if n == 0:
        print('0')
    else:
        binario= []
        while n>0:
            resto = n%2
            binario.append(resto)
            n = n//2
        binario.reverse()
        print(binario)
except ValueError:
    print('Please enter a natural number!')