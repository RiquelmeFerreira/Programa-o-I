def promocao1(menu):
    lista = []
    for i in range(len(menu)):
        for j in range(i, len(menu)):
            lista.append('{' + menu[i] + ', ' + menu[j] + '}')
    return lista
    
def combina(menu, i):
    lista = []
    for j in range(i, len(menu)):
        lista.append('{' + menu[i] + ', ' + menu[j] + '}')
    return lista
    
def promocao2(menu):
    lista = []
    for i in range(len(menu)):
        lista += combina(menu, i)
    return lista

print(promocao2(['canjica', 'milho', 'pamonha']))
    

            