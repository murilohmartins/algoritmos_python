import math
import cmath
def baskhara(a,b,c):
    if a == 0:
        return 'nao e de segundo grau'
    delta = b ** 2 - 4 * a * c
    raiz = cmath.sqrt(delta)
    div= 2*a

    x1 = (-b + raiz) / div
    x2 = (-b - raiz) / div

    if delta==0:
        return 'dupla', x1
    elif delta>0:
        return 'real', x1, x2
    else:
        return 'complexa', x1, x2

a= float(input("inform a "))
b= float(input("inform b "))
c= float(input("inform c "))
print(baskhara(a,b,c))
