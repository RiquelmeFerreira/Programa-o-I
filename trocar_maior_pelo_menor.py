def verifica_maior(lista):
    maior = 0
    for i in range(len(lista)):
        if lista[i] > maior:
            maior = lista[i]
    return i

def maior_pelo_menor(lista):
    m = lista[0]
    maior = verifica_maior(lista)
    for i in range(len(lista)-1, -1, -1):
        if lista[i] < m:
            m = lista[i]
            menor = i
    lista[menor], lista[maior] = lista[maior], lista[menor]
    
    return lista

print(maior_pelo_menor([5, 2, 3, 5, 10, 6]))

            
        