def meu_in(elem, lista):
    cont = 0
    for i in lista:
        if i == elem:
            cont += 1
    return cont
                   
def main():
    lista = input().split()
    cont = 0
    for i in range(len(lista)):
        saida = meu_in(lista[i], lista)
        if saida == 2:
            cont += 1
    print(f'{cont/2}')     
main()
