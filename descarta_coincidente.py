def coincidente(num):
    for i in range(len(num)):
        if int(num[i]) == i:
            return True
    return False

def main():
    n = int(input())
    aceitos = []
    descartados = []
    for i in range(n):
        num = input()
        if not coincidente(num):
            aceitos.append(num)
        if coincidente(num):
            descartados.append(num)
    print('---')
    print(f'{len(aceitos)} aceito(s)')
    for i in range(len(aceitos)):
        print(aceitos[i])
    print(f'{len(descartados)} descartados')
    for i in range(len(descartados)):
        print(descartados[i])
main()
