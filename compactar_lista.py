def calcula_verificador(num):
    soma = 0
    letras = 'abcdefghijk'
    for dig in str(num):
        if soma > 19:
            break
        soma += int(dig)
    resto = soma % 11
    saida = letras[resto]
    return saida

print(calcula_verificador(9954))

    
            