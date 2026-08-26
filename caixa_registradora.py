def caixa_registradora(lista, meta):
    soma = 0 
    c = 0 
    for i in range(len(lista)):
        soma += lista[i]
        if lista[i] < 1000:
            c += lista[i] * 0.05
        elif lista[i] >= 1000 and lista[i] < 5000:
            c += lista[i] * 0.1
        elif lista[i] >= 500: 
            c += lista[i] * 0.15
    if (soma - c) >= meta:
        situacao = 'Lucro'
    else:
        situacao = 'prejuizo' 
    return soma, c, situacao
            
print(caixa_registradora([1000, 2000, 5000, 2500, 950], 2000))
    