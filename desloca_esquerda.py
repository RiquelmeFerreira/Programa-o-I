def desloca_esquerda(lista, origem, destino):
    if origem > destino:
        for i in range(origem, destino, -1):
            lista[i], lista[i-1] = lista[i-1], lista[i]