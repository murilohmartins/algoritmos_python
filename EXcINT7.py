try:
    students= int(input('enter the number of students: '))
    grades= []
    countdown= 1
    for i in range (0, students):
        grade= int(input(f'enter student {countdown} grade: '))
        grades.append(grade)
        countdown+=1
    highestgrade= max(grades)
    studenthighestgrade= grades.index(highestgrade)+1
    lowestgrade= min(grades)
    studentlowestgrade= grades.index(lowestgrade)+1
    print(f'the student with the highest grade was {studenthighestgrade} and he scored {highestgrade}')
    print(f'the student with the lowest grade was {studentlowestgrade} and he scored {lowestgrade}')
    print(grades)
except ValueError:
    print('the number must be an integer')