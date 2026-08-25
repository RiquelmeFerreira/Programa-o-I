def trocas_adjacentes(lista):
    trocas = 0
    for i in range(0, len(lista)-1, 2):
        if lista[i+1] > lista[i]:
            lista[i], lista[i+1] = lista[i+1], lista[i]
            trocas += 1
        elif lista[i] % lista[i+1] == 0:
            lista[i], lista[i+1] = lista[i+1], lista[i]
            trocas += 1
    return trocas

print(trocas_adjacentes([2, 5, 8, 4, 3, 6, 7]))
        