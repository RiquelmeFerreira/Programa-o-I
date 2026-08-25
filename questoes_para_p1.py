def soma_valores():
    soma = 0
    while True:
        num = input()
        if num == '*':
            break
        soma += int(num)
    return soma

def main():
    soma_total = 0
    print(f'Relatório de novas questões:\n')
    while True:
        entrada = input()
        if entrada == '**':
            break
        s = soma_valores()
        print(f'{entrada}: {s}')
        soma_total += s
    print('---')
    print(f'Total de novas questões: {soma_total}')
main()
