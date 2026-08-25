n = int(input())

n1 = n // 10
n2 = n % 10
achou = False

seq = [n1, n2]

if n == n1 or n == n2:
    achou = True
while seq[-1] + seq[-2] <= n:
    seq.append(seq[-1] + seq[-2])
for numero in seq:
    print(numero)
    if numero == n:
        achou = True
print('----')
if achou:
    print(f'{n} é um repfigit')
else:
    print(f'{n} não é um repfigit')