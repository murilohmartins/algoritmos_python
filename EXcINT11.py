try:
    num1= int(input('enter the number to say if is a triangle: '))
    countup= 1
    if num1 <= 0:
        print('be sure the number is higher than 0')
    else:
        while countup * (countup + 1) * (countup + 2) <= num1:
            result= countup * (countup+1) * (countup+2)
            if result == num1:
                print(f'yes the number is a triangle and the n is {countup}')
                break
            countup +=1
        else:
            print('its not a triangle')
except ValueError:
    print('enter a integrade')