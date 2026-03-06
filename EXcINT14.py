try:
        num1= int(input('Enter a number: '))
        zero= 0
        if num1 <=0:
            print('Enter a number greater than zero')
        else:
            for i in range (1,num1):
                if num1 % i == 0:
                    zero = zero+i
            if zero == num1:
                print(f'is a perfect number')
            else:
                print(f'is not a perfect number')
except ValueError:
    print('Please enter an integer!')