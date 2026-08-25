lista = []
while True:
    alunos = input()
    if alunos == 'fim':
        break
    lista.append(alunos.split())
    
corte = int(input())
cont = 0    
for notas in lista:
    if int(notas[1]) >= corte:
        s1 = notas[0]
        s2 = int(notas[1])
        print(f'{s1}, {s2}')
        cont += 1
if cont == 0:
    print('nenhum canditado aprovado')
        