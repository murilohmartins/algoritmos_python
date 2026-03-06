num=int(input('choose a number: '))
total= 0
if num <= 1:
    print('the number must be greater than 1')
else:
    for i in range(0, num):
        actualnumber= i+1
        total= actualnumber + total
    print(total)