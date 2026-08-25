seq1 = input().split()
seq2 = input().split()

menor = seq1
maior = seq2

if len(seq2) < len(seq1):
    menor = seq2
    maior = seq1
    
for i in range(len(menor)):
    if menor[i] == maior[i]:
        print(f'{i+1}: {menor[i]}')    