def maior_slide(lista):
    sub = []
    maior = []
    for i in range(len(lista)):
        if i < len(lista) - 1 and lista[i] < lista[i+1]:
            sub.append(lista[i])
        else:
            sub.append(lista[i])
            if len(sub) >= len(maior):
                maior = sub
            sub = []
    return maior

print(maior_slide([1, 2, 3, 4, 2, 0, 1]))
print(maior_slide([7, 6, 2, 9, 10]))
print(maior_slide([7, 8, 9, 1, 2, 3, 0]))
