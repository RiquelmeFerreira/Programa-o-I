def melhor_funcionario():
    soma = 0
    while True:
        num = input()
        if num == '-': break
        soma += int(num)
    return soma

def main():
    nomes = lista = []
    maior = 0
    saida = ''
    while True:
        entrada = input()
        if entrada == 'fim': break
        
        nomes.append(entrada)
        funcionario = melhor_funcionario()
        lista.append(funcionario)
        
    for i in range(len(lista)):
        if lista[i] > maior:
            maior = lista[i]
            saida = nomes[i]
    print(f'Funcionário do mês: {saida}')             
main()