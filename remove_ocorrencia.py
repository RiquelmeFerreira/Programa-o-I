def remove_ocorrencia(lista, elem):
    for i in range(len(lista)-1, -1, -1):
        if lista[i] == elem:
            lista.pop(i)
    return lista[i]

print(remove_ocorrencia([1, 'Prog1', 3.4, 1], 2))