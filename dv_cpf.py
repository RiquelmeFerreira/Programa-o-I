def verifica_se_eh_10(cpf):
    if cpf == 10:
        cpf = 0
    return cpf

def calcula_cpf(cpf):
    j = 2
    soma = 0
    for i in range(len(cpf)-1, -1, -1):
        soma += int(cpf[i]) * j
        j += 1
    resto = (soma*10) % 11
    return resto

def calcula_digitos_verificacao(cpf):
    cpf1 = calcula_cpf(cpf)
    cpf4 = verifica_se_eh_10(cpf1)
    cpf += str(cpf4)
    cpf2 = calcula_cpf(cpf)
    cpf3 = verifica_se_eh_10(cpf2)
    saida = str(cpf4) + str(cpf3)
    return saida    