classe1 = int(input())
classe2 = int(input())
capacidade1, capacidade2 = 10, 100
vagas_p_2, vagas_outro_voo = 0, 0
original1, original2 = classe1, classe2

if classe1 > capacidade1 and classe2 < capacidade2:
    vagas = abs(classe1 - capacidade1)
    classe2 += vagas
    if classe2 >= 100:
        vagas_outro_voo = classe2 % 100
        vagas_p_2 = vagas - vagas_outro_voo
        soma = (classe1 - capacidade1) - vagas_outro_voo
    elif classe2 < 100:
        vagas = abs(classe1 - capacidade1)
        vagas_p_2 = vagas
elif classe1 > capacidade1 and classe2 == capacidade2:
    vagas_outro_voo = abs(classe1 - capacidade1)
elif classe1 < capacidade1 and classe2 > capacidade2:
    vagas_outro_voo = classe2 % 100
elif classe1 == capacidade1 and classe2 > capacidade2:
    vagas_outro_voo = classe2 % 100
elif classe1 > capacidade1 and classe2 > capacidade2:
    vagas = classe1 + classe2
    vagas_outro_voo = vagas % 110

soma = (original1 + original2) - vagas_outro_voo
print(f'Remanejados para a Classe 2: {vagas_p_2}')
print(f'Remanejados para outro voo: {vagas_outro_voo}')
print(f'total de embarcados: {soma}')