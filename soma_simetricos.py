def soma_simetricos(lista):
    lista_saida = []
    j = len(lista) - 1
    
    for i in range(len(lista)//2):
        soma = lista[i] + lista[j]
        j -= 1
        lista_saida.append(soma)
    
    if len(lista) % 2 != 0:
        lista_saida.append(lista[len(lista)//2])
        
    return lista_saida

print(soma_simetricos([1, 2, 3, 4, 5, 6]))
print(soma_simetricos([1, 2, 3, 4, 5, 6, 7]))