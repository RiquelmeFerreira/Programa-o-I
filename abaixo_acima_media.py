soma = 0
lista = []
while True:
    num = int(input())
    soma += num
    if num < 0 or soma > 100:
        break
    lista.append(num)
    media = soma / len(lista)
for i in range(len(lista)):
    if lista[i] > media:
        print(f'{lista[i]} > {media:.3f}')
    elif lista[i] < media:
        print(f'{lista[i]} < {media:.3f}')

