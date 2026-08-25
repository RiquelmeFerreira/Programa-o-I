n = int(input())
if n > 0:
    l = []
    soma = 0
    cont = 0
    for i in range(n):
        num = int(input())
        l.append(num)
        if num % 2 == 0:
            soma += num
            cont += 1
    media = soma / cont 
    abaixo = 0
    for i in range(len(l)):
        if l[i] < media:
            abaixo += 1
    print(f'soma: {soma}') 
    print(f'média: {media:.1f}')
    print(f'{abaixo} número(s) abaixo da média')