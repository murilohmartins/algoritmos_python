try:
    n = int(input(f"enter the number to now the harmonic: "))
    resultado = 0
    if n <= 0:
        print("be sure to enter a positive integrate only")
    else:
        for i in range(1, n+1):
            resultado += 1/i
        print (f'harmonic number is {resultado}')

except ValueError:
    print("enter a positive integrate only")

