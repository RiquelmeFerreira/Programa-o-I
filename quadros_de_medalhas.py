ouro_br = prata_br = bronze_br = 0
ouro_ita = prata_ita = bronze_ita = 0
brasil = input().split()
italia = input().split()

for i in range(len(brasil)):
    if brasil[i] == '0':
        ouro_br += 1
    elif brasil[i] == '1':
        prata_br += 1
    elif brasil[i] == '2':
        bronze_br += 1
for i in range(len(italia)):
    if italia[i] == '0':
        ouro_ita += 1
    elif italia[i] == '1':
        prata_ita += 1
    elif italia[i] == '3':
        bronze_ita += 1
saida = ''
if ouro_br > ouro_ita:
    saida = 'brasil'
elif ouro_ita > ouro_br:
    saida = 'italia'
else:
    if prata_br > prata_ita:
        saida = 'brasil'
    elif prata_ita > prata_br:
        saida = 'italia'
    else:
        if bronze_br > bronze_ita:
            saida = 'brasil'
        elif bronze_ita > bronze_br:
            saida = 'italia'
        else:
            saida = 'empate' 
print(saida)   
         