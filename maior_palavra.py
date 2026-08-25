def maior_palavra(listas):
    maior = ''
    for elem in listas:
        if len(elem) > len(maior):
            maior = elem
    return maior

def main():
    lista = []
    maior = ''
    
    while True:
        entrada = input().split()
        if entrada == ['fim']:
            break
        lista.append(entrada)
        
    pos = 0
    for i in range(len(lista)):
        if len(maior_palavra(lista[i])) > len(maior):
            maior = maior_palavra(lista[i])
            pos = i + 1

    print(f'Frase {pos}: {maior}')      
main()