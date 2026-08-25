def meu_in(elem, lista):
    cont = 0
    for i in lista:
        if i == elem:
            cont += 1
    return cont
def get_frequencia(lista):
    l = []
    processados = []
    for i in range(len(lista)):
        if meu_in(lista[i], processados) == 0:
            l.append(meu_in(lista[i], lista))
            processados.append(lista[i])
    return l