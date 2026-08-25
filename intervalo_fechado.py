inicio = int(input())
fim = int(input())
saida = ''

if inicio < fim:
    num = int(input())
    if num < inicio:
        saida = 'antes'
    elif num == inicio or num == fim:
        saida = 'no limite'
    elif num > fim:
        saida = 'depois'
    else:
        saida = 'dentro'

print(saida)