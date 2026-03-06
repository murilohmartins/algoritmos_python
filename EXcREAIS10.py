def grow(city, rate):
    return city*rate

try:
    a= int(input('inform the population for a: '))
    b = int (input('inform the population for b: '))
    countup= 0
    x = float(input('inform growing rate of A in decimals: '))+1
    y = float(input('inform growing rate of B in decimals: '))+1
    minor= min(a, b)
    bigger = max(a, b)
    if minor == a:
        minor_rate=x
        bigger_rate=y
    else:
        minor_rate=y
        bigger_rate=x
    if minor_rate<=bigger_rate:
        print(f'the biggest city wont be surpassed in population by the current rates')
    else:
        while True:
            minor= grow(minor, minor_rate)
            bigger= grow(bigger, bigger_rate)
            countup += 1
            if minor > bigger:
                print(f'in {countup} years the city will surpass in population')
                break
except ValueError:
    print('be sure to inform only numbers')
