n = int(input())
lista = []

for i in range(n):
    num = int(input())
    lista.append(num)
    
soma = 0
sinal = 1
for i in range(len(lista)-1, -1, -1):
    soma += sinal * lista[i]
    sinal *= -1
    
print(f'número mágico = {soma}')