def alunos_reprovados(alunos):
    cont = reg1 = 0
    while reg1 < len(alunos):
        if alunos[reg1] == 'f':
            cont += 1
        reg1 += 1
    return cont
 
def main():
    cont = 0
    while True:
        alunos = input()
        if alunos == '-': break
        elif alunos_reprovados(alunos) > 8:
            cont += 1
    print(f'{cont} alunos reprovados.')
main()