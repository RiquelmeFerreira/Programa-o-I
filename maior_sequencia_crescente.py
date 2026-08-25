def maior_sequencia(lista):
    maior = 0
    atual = 1
    for i in range(len(lista)):
        if lista[i] > lista[i-1]:
            atual += 1
        else:
            if atual > maior:
                maior = atual
            atual = 1
    if atual > maior:
        maior = atual
    return maior 


print(maior_sequencia([1, 2, 3, 5, 4, 6, 7, 8, 10]))
    