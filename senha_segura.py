def senha_segura(senha):
    saida = ''
    par = impar = True
    for i in range(len(senha)):
        if (i+1) % 2 == 0 and int(senha[i]) % 2 != 0 or len(senha) < 4:
            par = False
            saida = 'Senha insegura'
        elif (i+1) % 2 != 0 and int(senha[i]) % 2 == 0 or len(senha) < 4:
            impar = False
            saida = 'Senha insegura'
        elif par == True and impar == True and len(senha) >= 4:
            saida = 'Senha segura'
    return saida