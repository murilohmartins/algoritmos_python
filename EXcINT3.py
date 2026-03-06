show=int(input('choose a natural number: '))
if show<=0:
    print('number must be greater than 0')
else:
    countdown= 0
    primenumber= 2

    while countdown < show:
        divisible = False

        for i in range(2, primenumber):
            if primenumber % i == 0:
                divisible = True
                break
        if not divisible:
            print(primenumber)
            countdown += 1
        primenumber +=1