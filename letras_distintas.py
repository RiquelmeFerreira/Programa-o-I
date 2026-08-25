def meu_in(elem, lista):
    for i in range(len(lista)):
        if lista[i] == elem:
            return True
    return False
def main():
    palavra1 = input()
    palavra2 = input()
    cont = 0
    for i in range(len(palavra1)):
        if not meu_in(palavra1[i], palavra2):
            cont += 1
    print(cont)           
main()