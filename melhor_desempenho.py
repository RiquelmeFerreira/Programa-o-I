def verifica_testes(num):
    cont = 0
    for i in range(len(num)):
        if num[i] == '.':
            cont += 1
    return cont
    
def main():
    n = int(input())
    lista = []
    melhor = 0
    maior = 0
    
    for i in range(n):
        num = input()
        pontos = verifica_testes(num)
        lista.append(pontos)
        
        if lista[i] > maior:
            maior = lista[i]
            melhor = i+1
    print(melhor)
main()