def reducoes(seq):
    lista = []
    for i in range(len(seq)-1):
        dif = seq[i] - seq[i+1]
        if dif < 0:
            lista.append(0)
        else:
            lista.append(dif)
    return lista

print(reducoes([4, 2, 0, 6, 3, 4]))
print(reducoes([3, 0, 3, 6, 1]))
            
        