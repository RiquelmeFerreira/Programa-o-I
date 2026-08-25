meses = input().split()

#Passo 1: transformar as str em int.
for i in range(len(meses)):
    meses[i] = int(meses[i])
    
#Passo 2: Calcular a média dos bimestres.   
print('PRODUÇÃO POR BIMESTRE:\n')
bimestres = []
num_mes = 0
for i in range(0, len(meses), 2):
    num_mes += 1
    media = (meses[i] + meses[i+1]) / 2
    bimestres.append(int(media))
    print(f'Bimestre {num_mes}: {media:.1f}')
    
#Passo 3: Verificar se houve queda durante os meses.
print()
print('Bimestres em queda:\n')
cont = 0 
for i in range(1, len(bimestres)-1):
    if bimestres[i] < bimestres[i-1]:
    #começa no indice 1(i) e compara com o indice 0 (i-1).
        print(f'{i+1}')    
        cont += 1
if cont == 0:
    print('nenhum')     
     


        

    
