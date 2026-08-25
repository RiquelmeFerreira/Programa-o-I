def verifica_maior(lista):
    maior = 0
    for elem in lista:
        if len(elem) > maior:
            maior = len(elem)
    return maior
def sequencia_acima(seq, k):
    lista = []
    sub = []
    for i in range(len(seq)):
        if seq[i] > k:
            sub.append(seq[i])
        else:
            lista.append(sub)
            sub = []
    lista.append(sub)
    saida = verifica_maior(lista)
    return saida