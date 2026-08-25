def seleciona_sequencias(n, lista):
    cont = 0
    for i in range(len(lista)):
        if lista[i] > n:
            cont += 1
    if cont > (len(lista) / 2):
        return True
    return False

def main():
    n = int(input())
    lista = []
    pos = 0
    while True:
        l = input()
        if l == 'fim': break
        lista.append([int(x) for x in l.split()])
    for i in range(len(lista)):
        if seleciona_sequencias(n, lista[i]):
            pos = i + 1
            print(f'Sequência {pos}:', *lista[i])   
main()