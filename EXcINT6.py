try:
    semana= []
    for i in range (0,7):
        dia= int(input('what are the sales of this week?'))
        semana.append(dia)
        semana.index(max(semana)) + 1
    DiaMaiorVenda= semana.index(max(semana))+1
    maiorVenda= max(semana)
    print(f'todas as vendas {semana}')
    print(f'the day with more sales was: {DiaMaiorVenda} and sold {maiorVenda}')
except ValueError:
    print('the number must be an integer')