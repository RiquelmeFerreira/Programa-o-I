def conta_elementos(conjuntos):
    cont = 0
    for i in range(len(conjuntos)):
        cont += 1
    return cont

def main():
    conjunto_atual = []
    conjuntos = []
    while True:
        valor = input()
        if valor == 'fim':
            break
    #Quando valor == '-1' o conjunto atual entra no lista e o conjunto atual atualiza. 
        elif valor == '-1':
            conjuntos.append(conjunto_atual)
            conjunto_atual = []
    #Quando o valor for != de '-1' e 'fim' adiciona no conjunto atual.
        else:
            conjunto_atual.append(int(valor))
    num = 0
    pos = 0
    for i in range(len(conjuntos)):
        conta_elementos(conjuntos[i])
        if conta_elementos(conjuntos[i]) > num:
            num = conta_elementos(conjuntos[i])    
            pos = i + 1
    print(f"Conjunto {pos}: {num} elemento(s)")   
main()