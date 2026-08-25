def soma_alteradas(lista):
    sinal = 1
    soma = 0
    for i in range(len(lista)):
        if (i+1) % 2 != 0:
            lista[i] *= sinal
        else:
            lista[i] *= -sinal   
        soma += lista[i]
    return soma

print(soma_alteradas([10, 4, 8, 2, 6]))
            