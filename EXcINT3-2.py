
while True:
    try:
        num= int(input("Enter a number: "))
        countup= 0
        actualnum= 0
        impares= []
        if num<=0:
            print('the number is greater than 0')
        else:
            while countup<num:
                if actualnum % 2 != 0:
                    impares.append(actualnum)
                    countup += 1
                actualnum += 1
        print(impares)
        continuar =input("Do you want to continue (only y/n)?")
        if continuar.lower =='n':
            print('seeya')
            break
        else:
            print('lets move foward so ')

    except ValueError:
        print("must enter a positive integer")