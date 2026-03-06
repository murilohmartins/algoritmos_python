try:
    n1 = int(input('Enter a natural number: '))
    n2 = int(input('Enter a natural number: '))
    n3 = int(input('Enter a natural number: '))
    triangulo= []
    if n1+n2<=n3 or n1+n3<=n2 or n2+n3<=n1:
        print(f'nao é um triangulo')
    else:
        triangulo= [n1,n2,n3]
        triangulo.sort()
        if triangulo[2]**2 == triangulo[0]**2+ triangulo[1]**2:
            print('é um triangulo retangulo')
        else:
            print('apenas é um triangulo')


except ValueError:
    print('Please enter a natural number!')