def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def remove_palavras(frase, caracteres):
    saida = ''
    for i in range(len(frase)):
        if not meu_in(frase[i], caracteres):
            saida += frase[i]
    return saida

print(remove_palavras('Apalavrados', 'sodA'))
    