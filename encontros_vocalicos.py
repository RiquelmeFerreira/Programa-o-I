def encontros_vocalicos(palavra):
    encontro = ''
    vogal = 'aeiouAEIOU'
    l = []
    for i in range(len(palavra)-1):
        if palavra[i] in vogal:
            encontro += palavra[i]
        else:
            if len(encontro) >= 2:
                l.append(encontro)
            encontro = ''
    return l
print(encontros_vocalicos('cadeira'))
print(encontros_vocalicos('empreendor'))