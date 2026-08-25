def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def conta_estranho(lista1, lista2):
    estranhos = []
    cont = 0
    for i in range(len(lista1)):
#Verificamos se os elementos da lista 1 está na lista 2.
        if not meu_in(lista1[i], lista2):
#Em seguinda verificamos se tem alguns duplicados, se houver, ele não conta.
            if not meu_in(lista1[i], estranhos):
                cont += 1
                estranhos.append(lista1[i])
    return cont  

def main():
    seq1 = input().split()
    seq2 = input().split()
    resposta = conta_estranho(seq1, seq2)
    print(resposta)        
main()