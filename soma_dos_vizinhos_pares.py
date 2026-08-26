def remove_soma_de_vizinhos_pares(lista):
    lista.append(0)
    lista.insert(0, 0)
    for i in range(len(lista)-2, 1, -1):
        soma = lista[i-1] + lista[i+1]
        if soma % 2 == 0:
            lista.pop(i)
    lista.pop(0), lista.pop(-1)
    return lista

lista = [1, 2, 3, 5, 8, 4, -2]
saida = remove_soma_de_vizinhos_pares(lista)
print(saida)
