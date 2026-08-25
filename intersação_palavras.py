def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def main():
    frase1 = input().lower()
    frase2 = input().lower()
    frase1 = frase1.split()
    frase2 = frase2.split()
    lista = []
    for i in frase1:
        if meu_in(i, frase2) and not meu_in(i, lista):
            lista.append(i)
    for i in lista:
        print(i)
main()