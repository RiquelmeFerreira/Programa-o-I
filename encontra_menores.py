def encontra_menores(num, lista):
    saida = 0
    for i in range(len(lista)):
        if lista[i] < num:
            saida = lista[i]
            break
        else:
            saida = -1
    return saida