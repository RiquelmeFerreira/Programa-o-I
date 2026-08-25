def verifica_caractere(palavra, caractere, n):
    cont = 0
    for i in range(len(palavra)):
        if palavra[i] == caractere:
            cont += 1
    if cont > n:
        return True
    return False
        
def main():
    lista = []
    while True:
        palavra = input()
        if palavra == 'fim': break
        lista.append(palavra)

    caractere = input()
    n = int(input())
    teste = False
    
    for elem in lista:
        
        num = verifica_caractere(elem, caractere, n)
        if num:
            print(elem)
            teste = True
            
    if not teste:
        print('nenhuma palavra encontrada')
main()