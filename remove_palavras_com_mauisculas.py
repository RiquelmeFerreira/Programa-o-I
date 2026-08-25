def letra_maiuscula(palavra):
    for i in range(len(palavra)):
        if palavra[i] == palavra[i].upper():
            return True
    return False

def remove_palavras(lista):
    for i in range(len(lista)-1, -1, -1):
        if letra_maiuscula(lista[i]):
            lista.pop(i)
    return lista

print(remove_palavras(['arara', 'Tv', 'baCia', 'escola']))