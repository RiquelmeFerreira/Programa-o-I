def triplicados(elem, lista):
    cont = 0
    for i in lista:
        if i == elem:
            cont += 1
    if cont == 3:
        return True
    return False

def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False
         
def main():
    seq = input().split()
    saida = []
    for elem in seq:
        if triplicados(elem, seq) and not meu_in(elem, saida):
            saida.append(elem)
    for elem in saida:
        print(elem)
main()