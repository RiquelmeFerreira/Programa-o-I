def soma_lampadas(seq):
    cont = 0
    lista = []
    for i in range(len(seq)):
        if seq[i] == 'X':
            cont += 1
        else:
            if cont > 0:
                lista.append(cont)
                cont = 0
    if cont > 0:
        lista.append(cont)
        cont = 0
    return lista
def soma(elem):
    soma = 0
    for i in range(len(elem)):
        soma += elem[i]
    return soma   
def saida(elem):
    s = ''
    for i in range(len(elem)):
        if i == (len(elem) - 1):
            s += str(elem[i])
        else:
            s += str(elem[i]) + ' + '
    return s
def main():
    while True:
        seq = input()
        if seq == '.X.X.X.X.X': break
        l = soma_lampadas(seq)
        s1 = soma(l)
        if s1 > 0:
            print(f'{s1} falha(s): {saida(l)}')
        elif s1 == 0:
            print('0 falhas')
main()