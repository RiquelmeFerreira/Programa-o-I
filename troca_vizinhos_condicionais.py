def troca_vizinhos_condicionais(seq):
    for p in range(0, len(seq)-1, 2):
        if seq[p] > seq[p+1]:
            seq[p], seq[p+1] = seq[p+1], seq[p]
    return seq
            