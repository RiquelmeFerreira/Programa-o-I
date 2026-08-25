def melhor_voo(registro):
    pos = 0
    menor = float(registro[0])
    for valor in range(len(registro)):
        if float(registro[valor]) < menor:
            menor = float(registro[valor])
            pos = valor
    return pos
 
def main():
    lista_valor = []
    lista_conexao = []
    lista_tempo = []
    lista_nomes = []
    for _ in range(int(input())):
        entrada = input().split('|')
        lista_valor.append(entrada[0])
        lista_conexao.append(entrada[1])
        lista_tempo.append(entrada[2])
        lista_nomes.append(entrada[3])
    while True:
        quesitos = input()
        if quesitos == 'fim': break
        elif quesitos == 'valor':
            melhor = melhor_voo(lista_valor)
            print(lista_nomes[melhor])
        elif quesitos == 'conexões':
            melhor = melhor_voo(lista_conexao)
            print(lista_nomes[melhor])
        elif quesitos == 'tempo':
            melhor = melhor_voo(lista_tempo)
            print(lista_nomes[melhor])
main()