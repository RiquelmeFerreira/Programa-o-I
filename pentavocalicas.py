def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False        
    
def pentavocalicas(palavra):
    cont = 0
    l = []
    for letra in palavra:
        if letra in 'aeiou':
            if not meu_in(letra, l):
                cont += 1
                l.append(letra)
    if cont == 5:
        return True
    return False

def main():
    quantidade = 0
    lista = input().split()
    for i in lista:
        if pentavocalicas(i):
            quantidade += 1
    print(f'Quantidade de pentavocálicas: {quantidade}')
main()