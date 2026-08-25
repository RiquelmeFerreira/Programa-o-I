def auxiliar(seq):
    for i in range(len(seq)-1):
        if int(seq[i]) % 2 == int(seq[i+1]) % 2:
            return False
    return True
            
def destaca_oscilantes(codigos):
    for i in range(len(codigos)):
        if auxiliar(codigos[i]):
            codigos[i] = '*' + codigos[i]

