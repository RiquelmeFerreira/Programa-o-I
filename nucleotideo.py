entrada = input()
nucleotideo = ['A', 'T', 'C', 'G']
cont = [0, 0 ,0 ,0]

for i in range(len(entrada)):
    if entrada[i] == 'A':
        cont[0] += 1
    if entrada[i] == 'T':
        cont[1] += 1
    if entrada[i] == 'C':
        cont[2] += 1
    if entrada[i] == 'G':
        cont[3] += 1
maior = 0
for i in range(len(cont)):
    if cont[i] > maior:
        maior = cont[i]
        letra = nucleotideo[i]
print(f'{letra} - {maior} ocorrência(s)')