try:
    n= int(input('quantos numeros no total? '))
    valores= []
    contador = 0
    if n <= 0:
        print('please enter a positive integer')
    else:
        for i in range (0,n):
            valor= int(input(f'enter N°{i+1}: '))
            valores.append(valor)
        print(f'sua lista é {valores}')
        for i in range (0,len(valores)):
            if i>0:
                if valores[i] == valores[i-1]:
                    contador +=1
        print(contador)
except ValueError:
    print('enter a positive integer')
