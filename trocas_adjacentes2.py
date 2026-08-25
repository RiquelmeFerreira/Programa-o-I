def eh_multiplo(a, b):
    if a % b == 0 or b % a == 0:
        return True
def troca_adjacentes(seq):
    cont = 0 
    for i in range(0, len(seq)-1, 2):
        if seq[i] < seq[i+1] or eh_multiplo(seq[i], seq[i+1]):
            seq[i], seq[i+1] = seq[i+1], seq[i]
            cont += 1
    return cont 