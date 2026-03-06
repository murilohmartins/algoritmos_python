while True:
    try:
        prime= int(input('which number youre curious to know if its prime or not: '))
        if prime <=1:
            print('theres no prime number lower than 1')
        else:
            for i in range (2, prime):
                if prime % i == 0:
                    print('its not a prime number')
                    break
            else:
                print('its a prime number')

        continuar= str(input('do you want continue? to break type n:    '))
        if continuar.lower() == 'n':
            print('have a nice day')
            break

    except ValueError:
        print('enter a proper answer')