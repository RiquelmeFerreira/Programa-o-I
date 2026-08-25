letra = input().upper()
num = int(input())

if letra[0] == 'A' or letra[0] == 'B':
    prefixo = 'PQ'
else: 
    prefixo = 'WX'

if letra[0] == 'A' or letra[0] == 'B':
    parte_num = num * 5
else:
    parte_num = num * 7
    
if letra[1] == 'X':
    parte_final = parte_num + 10000
elif letra[1] == 'Z':
    parte_final = parte_num + 50000
else:
    parte_final = parte_num + 90000

print(f'novo código: {prefixo}-{parte_final}') 
