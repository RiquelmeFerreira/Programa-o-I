def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def remove_todos(lista, valor):
    saida = []
    for i in range(len(lista)):
        if lista[i] != valor and not meu_in(lista[i], saida):
            saida.append(lista[i])
    return saida

print(remove_todos([3, 5, 2, 5, 7, 5, 1], 5))
        
    