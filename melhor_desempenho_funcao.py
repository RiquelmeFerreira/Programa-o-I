def conta_testes(lista):
    cont = 0
    for i in range(len(lista)):
        if lista[i] == '.':
            cont += 1
    return cont

def melhor_desempenho(resultados):
    maior = 0
    for i in range(len(resultados)):
        if conta_testes(resultados[i]) > maior:
            maior = conta_testes(resultados[i])
            return i + 1
    return -1

l = ['ff**', 'ff*ff', 'f**f']
print(melhor_desempenho(l))
         
    