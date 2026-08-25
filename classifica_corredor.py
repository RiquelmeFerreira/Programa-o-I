km = float(input('Distãncia em km: '))
hora = float(input('Tempo em horas: ')) #apenas entradas em horas e não minutos

if hora > 0:
    velocidade = km / hora
    if velocidade < 10:
        print(f'corredor iniciante: {velocidade:.2f}km/h')
    elif velocidade >= 10 and velocidade <= 15:
        print(f'corredor amador: {velocidade:.2f}km/h')
    else:
        print(f'corredor profissional: {velocidade:.2f}km')