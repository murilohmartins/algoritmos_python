try:
    countup= 1
    evensum= 0
    nums= int(input('enter the desired number: '))
    if nums <=0:
        print('the number must be higher than zero')
    else:
        for i in range (0,nums):
            if countup % 2 == 0:
                evensum += countup
            countup +=1
            print(evensum)
except ValueError:
    print('the number must be an integer')
