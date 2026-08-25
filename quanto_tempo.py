def quanto_tempo(horario1, horario2):
    p1 = horario1.split(':')
    p2 = horario2.split(':')
    
    h1, m1 = int(p1[0]), int(p1[1])
    h2, m2 = int(p2[0]), int(p2[1])
    
    hora1, hora2, = (h1 * 60) + m1, (h2 * 60) + m2
    tempo = abs(hora1 - hora2)
    
    return f'{tempo//60} hora(s) e {tempo%60} minuto(s)'

