def maior_palavra(lista):
    maior = ''
    for i in range(len(lista)):
        if len(lista[i]) > len(maior):
            maior = lista[i]
    return maior
        
def main():
    maior = ''
    pos = 0
    while True:
        seq = input().split()
        if seq == ['fim']: break
        saida = maior_palavra(seq)
        if len(saida) > len(maior):
            maior = saida
    print(f'{maior}')
main()