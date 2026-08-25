def conta_pares(conjuntos):
    cont = 0
    for i in range(len(conjuntos)):
        if int(conjuntos[i]) % 2 == 0:
            cont += 1
    if cont > (len(conjuntos) - cont):
        return True
    return False

def main():
    conjuntos = []
    while True:
        seq = input().split()
        if seq[0] == 'fim':
            break
        else:
            conjuntos.append(seq)
    cont = 0
    saida = []
    for i in range(len(conjuntos)):
        if conta_pares(conjuntos[i]):
            cont += 1
            saida.append(conjuntos[i])
    print(f'filtradas: {cont}')
    for i in range(len(saida)):
        saida[i][i] = int(saida[i][i])
        print(*saida[i])
main()
