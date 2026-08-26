def maioridade_penal(nomes, idades):
    nomes = nomes.split()
    idades = idades.split()
    saida = ''
    for i in range(len(idades)):
        if int(idades[i]) >= 18:
            if saida != '':
                saida += ' '
            saida += nomes[i]
    return saida