import math
primeiro = ''
ultimo =''
for i in range (1000,10000):
    s=str(i)
    primeiro = s[:2]
    ultimo = s[-2:]
    if math.sqrt(i) == int(primeiro)+ int(ultimo):
        print(i)