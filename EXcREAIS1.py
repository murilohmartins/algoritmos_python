capital= float(input('enter your capital: '))
juros= float(input('enter your interest rate in %(ex:20): '))
jurosdecimal= juros/100
novocapital= 0
for i in range (0,12):
    ganho= capital*jurosdecimal
    novocapital= capital + ganho
    capital= novocapital
    print(f"{capital:.2f}")