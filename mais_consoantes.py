def conta_caractere(palavra):
    vogais = 'aeiou'
    cont_vogias = cont_cons = 0
    for i in range(len(palavra)):
        if palavra[i] in vogais:
            cont_vogias += 1
        elif palavra[i] not in vogais:
            cont_cons += 1
    if cont_cons > cont_vogias:
        return True
    return False

def main():
    cont = 0
    while True:
        palavra = input().lower()
        cont += 1
        if conta_caractere(palavra):
            break
    print(cont)
main()