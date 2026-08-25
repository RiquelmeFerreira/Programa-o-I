comeco_da_frase = input() 
final_da_frase = input()

espaco = ' '
soma_tamanho = len(comeco_da_frase) + len(final_da_frase)
diferenca = 48 - soma_tamanho 
pontos = diferenca * '.'

print(f'{comeco_da_frase}{espaco}{pontos}{espaco}{final_da_frase}')
