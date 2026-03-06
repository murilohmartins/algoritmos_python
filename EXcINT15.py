try:
    while True:
        n1=0
        n2=1
        n3=0
        n= int(input('Enter a number: '))
        if n <=0:
            print('enter a number greater than 0')
        elif n== 1:
            print(0)
        elif n==2:
            print(1)
        else:
            for i in range (2,n):
                n3= n1+n2
                n1= n2
                n2= n3
            print(n3)
        continuar = str(input('Do you want to continue? [Y/N]')).upper()
        if continuar == 'N':
            print('Goodbye!')
            break
        if continuar != 'Y' and continuar != 'N':
            print('Please enter either Y or N!')
            continue
except ValueError:
    print('Please enter an integer!')