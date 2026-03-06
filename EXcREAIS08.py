def media_aluno(a,b,c):
    return (a+b+c)/3

try:
    n = int(input('inform the number of students: '))
    contador_aprovados = 0
    contador_reprovados = 0
    media_turma= 0
    if n<=0:
        print('be sure to inform a number greater than 0')
    else:
        for i in range (1,n+1):
            a= float(input(f'inform the grade for the {i}student: '))
            b= float(input(f'inform the grade for the {i}student: '))
            c= float(input(f'inform the grade for the {i}student: '))
            nota = media_aluno(a,b,c)
            print(f'media do aluno {i} is equal to {nota}')
            if nota > 5:    
                contador_aprovados +=1
            else:
                contador_reprovados +=1
            media_turma= media_turma+nota
        media_turma= media_turma/n
        print(f'media da turma {media_turma}')
        print(f'n de aprovados {contador_aprovados}')
        print(f'n de reprovados {contador_reprovados}')
except ValueError:
    print('be sure to inform only numbers')