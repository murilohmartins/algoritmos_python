numbers = (10, 20, 30, 40, 50)
contador= 0
number = int(input('enter a number till 5: '))
if number > 5:
    print('number must be less than 5')
else:
    while contador < number:
        print(numbers[contador] ** 2)
        contador += 1;



