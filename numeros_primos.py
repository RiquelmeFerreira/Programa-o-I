def numero_primo(num):
    cont = 0
    num = int(num)
    for i in range(1, num+1):
        if num % i == 0:
            cont += 1
    if cont == 2:
        return True
    return False
    
def main():
    cont = 0
    while True:
        num = input()
        if num == '0': break
        elif numero_primo(num):
            cont += 1
    print(f'quantidade de número(s) de primo(s): {cont}')
main()