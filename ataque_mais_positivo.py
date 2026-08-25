def media_gols(lista_gols):
    soma = 0
    for i in range(len(lista_gols)):
        soma += lista_gols[i]
    media = soma / len(lista_gols)
    return media

def mais_gols(lista_time, lista_gols):
    maior = 0
    for i in range(len(lista_gols)):
        if lista_gols[i] >= maior:
            maior = lista_gols[i]
    melhor = []
    for i in range(len(lista_gols)):
        if lista_gols[i] == maior:
            melhor.append(lista_time[i])
    return melhor, maior
    
def main():
    n = int(input())
    lista_times = []
    lista_gols = []
    for i in range(n):
        time = input()
        gols = int(input())
        lista_times.append(time)
        lista_gols.append(gols)
    med = media_gols(lista_gols)
    times, gol = mais_gols(lista_times, lista_gols)
    print(f'Time(s) com melhor ataque({gol} gol(s)):')
    for time in times:
        print(time)
    print(f'\nMédia de gols marcados: {med:.1f}')
main()