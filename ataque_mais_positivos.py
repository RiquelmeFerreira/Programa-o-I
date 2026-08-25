def melhor_ataque(lista):
    maior = 0
    for i in range(len(lista)):
        if lista[i] >= maior:
            maior = lista[i]
    return maior

def calcula_media(lista):
    soma = 0
    for elem in lista:
        soma += elem
    media = soma / len(lista)
    return media

def melhor_time(times, gols):
    lista = []
    for i in range(len(gols)):
        if gols[i] == melhor_ataque(gols):
            lista.append(times[i])
    return lista

def main():
    lista_gols = []
    lista_times = []
    
    for i in range(int(input())):
        time = input()
        gols = int(input())
        lista_times.append(time)
        lista_gols.append(gols)
    print(f'time(s) com melhor ataque ({melhor_ataque(lista_gols)} gol(s)):')
    
    saida = melhor_time(lista_times, lista_gols)    
    for elem in saida:
        print(elem)
    print(f'\nMédia de gols marcados: {calcula_media(lista_gols):.1f}')
main()