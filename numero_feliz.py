def num_feliz(num):
    soma = 0
    while num > 0:
        dig = num % 10
        soma += dig * dig
        num //= 10
    return soma

def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def verifica_num(num):
    visitados = []
    while num != 1:
        if meu_in(num, visitados):
            return False
        visitados.append(num)
        num = num_feliz(num)
    return True

def main():
    numbers = input().split()
    for num in numbers:
        num = int(num)
        if verifica_num(num):
            print(f'{num} é um número feliz')
        else:
            print(f'{num} não é um número feliz')
main()