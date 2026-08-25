k = int(input())
lista = input().split()

for i in range(len(lista)):
    lista[i] = int(lista[i])
if len(lista) > 1:
    for i in range(len(lista)-1):
        if lista[i] + lista[i+1] == k:
            p1 = lista[i]
            p2 = lista[i+1]
            print(f'{p1} {p2}')
    