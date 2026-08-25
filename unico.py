def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def unico(string):
    saida = ''
    for i in range(len(string)):
        if not meu_in(string[i], saida):
            saida += string[i]
    return saida

print(unico('aa***zzzxxb+++'))