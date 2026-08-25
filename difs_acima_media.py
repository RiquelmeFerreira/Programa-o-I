lista = []
while True:
    num = input()
    if num == '0 0': break
    lista.append(num.split())
    
absoluta = []
soma = 0
for i in range(len(lista)):
    ab = abs(int(lista[i][0]) - int(lista[i][1]))
    soma += ab
    absoluta.append(ab)
    
media = soma / len(absoluta)
for i in range(len(absoluta)):  
    if absoluta[i] > media:
        print(f'{i+1}')
