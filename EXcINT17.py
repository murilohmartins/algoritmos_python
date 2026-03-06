try:
    decimal= 0
    binario= 0
    valid = True
    n=str(input('Enter a number in binary base to be converted to decimal: '))
    for i in range (0,len(n)):
        if n[i] != '0' and n[i] != '1':
            print('be sure its only 1 or 0')
            valid = False
            break
    if valid == True:
        for i in range (0,len(n)):
            binario= int(n[i]) * 2**(len(n)-1-i)
            decimal= decimal+binario
        print(decimal)
except ValueError:
    print('Please enter a natural number greater than 0!')