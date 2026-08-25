nome = input().split()
conta = float(nome[1])
lista = []

while True:
    operacao = input()
    if operacao == '3': break
    lista.append(operacao.split())
    
for i in range(len(lista)):
    if lista[i][0] == '1':
        conta -= float(lista[i][1])
    elif lista[i][0] == '2':
        conta += float(lista[i][1])
print(f'Saldo é R$ {conta:.2f} na conta de {nome[0]}') 
    