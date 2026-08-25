lista = []
while True:
    number = input()
    if number == '-': break
    lista.append(float(number))
    
limite = float(input())
soma = 0
for i in range(len(lista)):
    soma += lista[i]
    media = soma / (i + 1)
    if media > limite:
        print(f'media = {media:.1f}')
        print(f'num = {i+1}')
        break
else:
    print('limite não alcançado')
