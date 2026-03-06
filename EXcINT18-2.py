try:
    while True:
        n= int(input('Enter a natural number: '))
        binario = ''
        if n == 0:
            print(0)
        else:
            while n > 0:
                resto = n%2
                n = n//2
                binario = str(resto)+binario
            print(binario)
        continuar = str(input('Continuar? [y/n] '))
        if continuar.lower() == 'n':
            print('Goodbye!')
            break
except ValueError:
    print('Please enter a natural number!')
