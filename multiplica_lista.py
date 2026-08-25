def adiciona_na_lista(lista1, lista2):
    for elem in lista1:
        lista2.append(elem)
        
def multiplica_lista(n, lista):
    l = []
    for i in range(n):
       saida = adiciona_na_lista(lista, l)
    return l

print(multiplica_lista(3, ['joao', 'pedro']))
        
        