try:
    n = int(input('enter n: '))
    lista=[]
    soma= 0
    if n <=0:
        print('be sure to enter a number greater than 0')
    else:
        for i in range (0,n):
            lista.append(i)
        for i in range (0,n):
            if lista[i] % 10 == 0:
                soma = soma + lista[i]
                print(lista[i])
        print(soma)
except ValueError:
    print('be sure to enter a number greater than 0')