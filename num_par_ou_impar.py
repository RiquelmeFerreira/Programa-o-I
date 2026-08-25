number = int(input())
saida = ''

if number == 0:
    saida = 'Zero'
elif number % 2 == 0 and number > 0:
    saida = 'Positivo par'
elif number % 2 == 1 and number > 0:
    saida = 'Positivo ímpar'
elif number % 2 == 0 and number < 0:
    saida = 'Negativo par'
else:
    saida = 'Negativo ímpar'

print(saida)