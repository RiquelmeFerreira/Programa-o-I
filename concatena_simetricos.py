def concatena_simetricos(lista):
    lista_saida = []
    j  = len(lista) - 1
    saida = ''
    
    for i in range(len(lista)//2):
        if lista[i] > lista[j]:
            saida += lista[j] + lista[i]
        else:
            saida += lista[i] + lista[j]
            
        j -= 1
        lista_saida.append(saida)
        saida = ''    
        
    if len(lista) % 2 != 0:
        lista_saida.append(lista[len(lista)//2])
    return lista_saida

print(concatena_simetricos(['bola', 'tv', 'zebra', 'arara']))
print(concatena_simetricos(['ab', 'cd', 'ef', 'gh', 'ij']))
print(concatena_simetricos(['cd', 'ls', 'ck']))


        
        