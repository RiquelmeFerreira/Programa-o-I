valor = int(input())
lista = input().split()

for i in range(len(lista)):
    lista[i] = int(lista[i])

cont = 0
saida = ''
for i in range(len(lista)):
    if valor == int(lista[i]):
        cont += 1
        if saida != '':
            saida += ' '
        saida += str(i)
        
             
if cont == 0:
    print('-1')
else:
    print(saida)

        