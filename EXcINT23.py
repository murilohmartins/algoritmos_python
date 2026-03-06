try:
    n= int(input('enter a positive integer: '))
    lista = []
    contador = 1
    atual = 0
    if n<=0:
        print('enter a positive integer')
    else:
        for i in range(0,n):
            num= int(input(f'enter a n°{i+1}: '))
            lista.append(num)
        print(f'sua lista é {lista}')
        for i in range(0,len(lista)):
            if i>0:
                if lista[i]>lista[i-1]:
                    contador +=1
                    if atual<contador:
                        atual = contador
                if lista[i]<=lista[i-1]:
                    if atual<contador:
                        atual= contador
                    contador = 1
        print(atual)
except ValueError:
    print('enter a positive integer')