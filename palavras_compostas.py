def busca_hifen(palavra):
    for i in range(len(palavra)):
        if palavra[i] == '-':
            return True
    return False

def palavra_composto(palavras):
    lista = []
    for elem in palavras:
        if busca_hifen(elem):
            lista.append(elem)
    return lista

print(palavra_composto(['universidade', 'recem-nascido', 'andorinha-do-mar', 'mal-entendido']))
            