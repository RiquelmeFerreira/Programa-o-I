def meu_reverse(lista):
    j = len(lista)-1
    for i in range(len(lista)//2):
        lista[i], lista[j] = lista[j], lista[i]
        j -= 1
    return lista

print(meu_reverse([1, 2, 3, 4, 5, 6]))