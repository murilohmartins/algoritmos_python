try:

    num1= int(input("Enter a number to be the base: "))
    num2= int(input("Enter another number to be the exponente: "))
    if num2<=0:
        print('the number must be a natural')
    else:
        total= num1**num2
        print(total)
except ValueError:
    print('the number must be an integer')