def conta_letra(letra, palavra):
    for i in palavra:
        if i == letra:
            return True
    return False
        
def palavra_com_caractere(palavras, caractere):
    cont = 0
    for elem in palavras:
        if conta_letra(caractere, elem):
            cont += 1
    return cont 

print(palavra_com_caractere(['carro', 'cachorro', 'riquelme'], 'e'))