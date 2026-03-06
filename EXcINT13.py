try:
    while True:
        num1= int(input('enter n1: '))
        if num1 <= 0:
            print('n1 is cant be less or equal than 0')
            continue
        num2= int(input('enter n2: '))
        if num2 <= 0:
            print('n2 is cant be less or equal than 0')
            continue
        while num2 != 0:
            resto = num1 % num2
            num1 = num2
            num2 = resto

        print(num1)
        continuar= str(input('Do you want to continue? [y/n]')).lower()
        if continuar == 'n':
            print('goodbye')
            break
except ValueError:
    print('enter a integer')