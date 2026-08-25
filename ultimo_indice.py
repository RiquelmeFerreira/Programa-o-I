def ultimo_indice(num, lista):
    pos = -1
    for i in range(len(lista)):
        if lista[i] == num:
            pos = i
    return pos
