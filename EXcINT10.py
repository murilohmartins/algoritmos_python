try:
    num1= int(input('enter the desired number to find the multiples: '))
    A= int(input('enter the A: '))
    B= int(input('enter the B: '))
    i= 0
    numbers= []
    countdown = 0
    if num1 <= 0 or A <= 0 or B <= 0:
        print('be sure all numbers are higher than 0')
    else:
        while countdown < num1:
            if i % A == 0 or i % B == 0:
                numbers.append(i)
                countdown += 1
            i += 1
        print(numbers)

except ValueError:
    print('enter only integrades')