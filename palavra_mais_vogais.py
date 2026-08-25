def for_elem_in_lista(lista, frase):
    for elem in frase:
        lista.append(elem)
        
def palavra_mais_vogais(frase):
    cont = 0
    vogais = 'aeiou'
    for i in range(len(frase)):
        if frase[i] in vogais:
            cont += 1
    return cont

def main():
    lista = []
    while True:
        frase = input().split()
        if frase == ['fim']: break
        for_elem_in_lista(lista, frase)
    maior = 0
    for elem in lista:
        if palavra_mais_vogais(elem) > maior:
            maior = palavra_mais_vogais(elem)
            palavra = elem
    if maior > 0:
        print(f'{palavra}: {maior}')
main()
        