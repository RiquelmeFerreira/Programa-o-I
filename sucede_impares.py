def meu_in(elem, lista):
    for i in lista:
        if i == elem:
            return True
    return False

def sucede_impares(num):
    lista = []
    for i in range(len(num)):
        if num[i] % 2 != 0 and num[i+1] % 2 == 0:
            if not meu_in(num[i+1], lista):
                lista.append(num[i+1])
    return lista

print(sucede_impares([15, 2, 4, 3, 8, 7, 6]))
print(sucede_impares([4, 3, 2, 2, 4, 5, 2]))
print(sucede_impares([1, 5, 4, 3, 8, 10]))