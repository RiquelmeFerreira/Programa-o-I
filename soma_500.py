lista = []
while True:
    num = int(input())
    if num < 0: break
    lista.append(num)
soma = 0 
for i in range(len(lista)):
    soma += lista[i]
media = soma / len(lista)
print(soma)
print(media)
print(len(lista))      