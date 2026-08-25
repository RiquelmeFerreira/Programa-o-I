linha = int(input())
coluna = int(input())
comando = input()
L, C = linha, coluna

if linha == 0 and comando == 'aci' or linha == 23 and comando == 'aba':
    L, C = linha, coluna
elif comando == 'dir':
    C = coluna + 1 
elif comando == 'esq':
    C = coluna - 1
elif comando == 'aba':
    L = linha + 1 
elif comando == 'aci':
    L = linha - 1
    
print(f'({L}, {C})')