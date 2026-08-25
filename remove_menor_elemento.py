def remove_menor_elemento(lista):
    menor = lista[0]
    pos = 0
    for i in range(1, len(lista)):
        if lista[i] < menor:
            menor = lista[i]
            pos = i
    lista.pop(pos)
    return lista

print(remove_menor_elemento([8,3,5,9,7]))