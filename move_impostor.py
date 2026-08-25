def encontra_impostor(lista):
    for i in range(1, len(lista)):
        if lista[i] < lista[i-1]:
            return i
            
def move_impostor(lista):
    i = encontra_impostor(lista)
    while i > 0 and lista[i-1] > lista[i]:
        lista[i], lista[i-1] = lista[i-1], lista[i]
        i -= 1
    return lista

print(move_impostor([3, 7, 18, 4]))