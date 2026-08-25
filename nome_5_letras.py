# Esse programa printa apenas as 5 primeiras letras do nome da entrada
nome = input()
name = 0
if len(nome) >= 5:
    name = nome[0] + nome[1] + nome[2] + nome[3] + nome[4]
elif len(nome) == 4:
    name = nome[0] + nome[1] + nome[2] + nome[3]
elif len(nome) == 3:
    name = nome[0] + nome[1] + nome[2]
elif len(nome) == 2:
    name = nome[0] + nome[1]
elif len(nome) == 1:
    name = nome[0]
     
print(f'nome = {name}')