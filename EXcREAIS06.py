import math
n= int(input('inform how many interactions you desire'))
x= float(input('inform x'))
result= 0
for i in range (0,n):
        cos_x= ((-1)**i) * (x**(2*i)) / math.factorial(2*i)
        result+= cos_x
print(f'{result}')