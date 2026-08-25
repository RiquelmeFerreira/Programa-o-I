fator = float(input())
lista = input().split()

for i in range(len(lista)):
    lista[i] = int(lista[i])
soma = 0
lista2 = []

for i in range(len(lista)-1):
    var = abs(lista[i] - lista[i+1])
    soma += var
    lista2.append(var)
    
media = soma / len(lista2)
limiar = media * fator

print(f'limiar: {limiar:.2f}')
for i in range(len(lista)-1):
    if lista2[i] > media:
        print(f'variação {i+1:>2} = |{lista[i]:>2} - {lista[i+1]:>2}| = {lista2[i]}')   