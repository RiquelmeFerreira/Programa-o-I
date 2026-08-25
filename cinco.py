def cinco(elem):
    tem_1 = tem_3 = tem_5 = False
    tem_7 = tem_9 = False
    for i in range(len(elem)):
        if elem[i] == '1':
            tem_1 = True
        if elem[i] == '3':
            tem_3 = True
        if elem[i] == '5':
            tem_5 = True
        if elem[i] == '7':
            tem_7 = True
        if elem[i] == '9':
            tem_9 = True
        if tem_1 == tem_3 == tem_5 == tem_7 == tem_9 == True:
            return True
    return False
         
def main():
    seq = input().split()
    cont = 0
    for elem in seq:
        if cinco(elem):
            cont += 1
    print(cont)
main()