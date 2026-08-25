def trocas_vizinhos_condicionais(lista):
    for i in range(0, len(lista)-1, 2):
        if lista[i] > lista[i+1]:
            lista[i], lista[i+1] = lista[i+1], lista[i]
    return lista

print(trocas_vizinhos_condicionais(['casa', 'abacate', 'boi', 'casa', 'jornal', 'elo', 'faca']))