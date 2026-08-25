def encontra_vocalicos(palavra):
    vogais = 'aeiouAEIOU'
    for i in range(len(palavra)-1):
        if palavra[i] in vogais and palavra[i+1] in vogais:
            return True
    return False
        
def main():
    n = int(input())
    com = 0
    sem = 0
    for i in range(n):
        palavra = input()
        if encontra_vocalicos(palavra):
            com += 1
        else:
            sem += 1
    print(f'com = {com}')
    print(f'sem = {sem}')
        
main()
    