try:
    n= int(input("inform N "))
    contador = 0
    for i in range(1, n+1):
        h1 = False
        h2 = False
        x=float(input("inform x "))
        y=float(input("inform y "))
        if x<=0 and y<=0 and y+x**2+2*x-3<=0:
            h1 = True
        if x>=0 and y+x**2-2*x-3<=0:
            h2 = True
        if h1 == True or h2 == True:
            contador +=1
            print('belongs to h')
    print(f'total: {contador}')
except ValueError:
    print('be sure to enter only numeric values')