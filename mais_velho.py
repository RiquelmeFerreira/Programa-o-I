nome1 = input()
ano1 = int(input())
mes1 = int(input())
dia1 = int(input())
nome2 = input()
ano2 = int(input())
mes2 = int(input())
dia2 = int(input())

if (ano1, mes1, dia1) < (ano2, mes2, dia2):
    print(nome1)
elif (ano2, mes2, dia2) < (ano1, mes1, dia1):
    print(nome2)
else:
    print('nenhum')