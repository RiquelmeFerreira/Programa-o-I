def calcula_verificador(num):
    soma = 0
    letras = 'abcdefghijk'
    for dig in str(num):
        if soma > 19:
            break
        soma += int(dig)
    resto = soma % 11
    return letras[resto]
    
    