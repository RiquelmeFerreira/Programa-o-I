def gera_emails(nomes):
    ccc = '@ccc.ufcg.edu.br'
    lista_emails = []
    for i in range(len(nomes)):
        nomes_min = nomes[i].lower()
        lista = nomes_min.split()
        nome1 = lista[0]
        nome2 = lista[-1]
        emails = nome1 + '.' + nome2 + ccc
        lista_emails.append(emails)
    return lista_emails

print(gera_emails(['Mariana Lima Silva', 'João Pedro Alves', 'Lucas Riquelme Ferreira Alexandre']))