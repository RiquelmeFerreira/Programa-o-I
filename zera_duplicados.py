def duplicados(lista, i):
    for j in range(i+1, len(lista)):
        if lista[i] == lista[j] and lista[j] != 0:
            lista[j] = 0
            break
    
def zera_duplicados(lista):
    for i in range(len(lista)):
        duplicados(lista, i)
    return lista
        
print(zera_duplicados([1, 3, 2, 3, 3, 7, 7, 4, 9]))