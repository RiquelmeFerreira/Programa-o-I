def saida(lista):
    saida = ''
    for i in range(len(lista)-1, -1, -1):
        if lista[i] >= 10:
            dig = chr(97 + lista[i] - 10)
            saida += dig
        else:
            saida += str(lista[i])
    return saida
            
def main():
    lista = []
    num = int(input())
    num1 = num // 16
    num2 = num % 16
    
    print(f'q = {num1}, r = {num2}')
    lista.append(num2)    
    
    while num1 > 0:
        num3 = num1 // 16
        resto = num1 % 16
        print(f'q = {num3}, r = {resto}')
        num1 = num3 
        lista.append(resto)
        
    print(saida(lista))
main()