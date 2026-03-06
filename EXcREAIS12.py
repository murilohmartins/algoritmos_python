soma= 1
soma2= 1
soma_neg= 0
soma_pos=0
soma_neg2=0
soma_pos2=0
for i in range (1,10000):
    soma+= (-1)**i*1/(i+1)
    termo = (-1) ** i * 1 / (i + 1)

    if termo > 0:
        soma_pos += termo
    else:
        soma_neg += termo
print(soma)
print(soma_pos)
print(soma_neg)
for i in range(10000, 0, -1):
    soma2+= (-1)**i*1/(i+1)
    termo = (-1) ** i * 1 / (i + 1)

    if termo > 0:
        soma_pos2 += termo
    else:
        soma_neg2 += termo
print(soma2)
print(soma_pos2)
print(soma_neg2)