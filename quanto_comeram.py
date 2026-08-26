def quantos_comeram(N, lista):
    soma = 0
    for i in range(len(lista)):
        n = N - lista[i]
        if n >= 0:
            N -= lista[i]
            soma += lista[i]
    return soma

print(quantos_comeram(10, [10, 10]))
print(quantos_comeram(12, [10, 10]))
print(quantos_comeram(5, [2, 3, 5]))
print(quantos_comeram(4, [5, 3]))
    
    
