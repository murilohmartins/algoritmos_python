import math
x = float(input('enter x'))
e = float(input('enter e'))
acumulador = 0
i=0
if e>0:
        while True:
            sen_x= ((-1)**i)*(x**(2*i+1)/math.factorial(2*i+1))
            print(sen_x)
            if abs(sen_x) < e:
                print(sen_x)
                break
            acumulador += sen_x
            print(acumulador)
            i += 1


