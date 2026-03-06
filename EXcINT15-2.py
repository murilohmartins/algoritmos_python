try:
    n=int(input('Enter a number: '))
    n1= 0
    n2= 1
    n4= 0
    if n<=0:
        print('enter a number greater than 0')
    else:
        for i in range (0,n):
            n3= n2+n1
            n1= n2
            n2= n3
            n4= n2%n1
            print(n4)


except ValueError:
    print('Please enter an integer!')