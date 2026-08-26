def busca(seq, valor):
    indice = -1
    for i in range(len(seq)):
        if seq[i] == valor:
            indice = i
            break
        else:
            indice = -1
    return indice 