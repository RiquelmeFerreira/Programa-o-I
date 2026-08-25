def maior_palavra(frase):
    maior = ''
    atual = ''
    
    for letra in frase:
        if letra != ' ':
            atual += letra
        else:
            if len(atual) >= len(maior):
                maior = atual
            atual = ''
            
    if len(atual) >= len(maior):
        maior = atual
    return maior

print(maior_palavra('eu estudo computaçao na universidade de campina grande'))