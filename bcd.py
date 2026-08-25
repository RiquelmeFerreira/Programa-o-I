def bcd(bcd1, bcd2):
    if int(bcd1, 2) > 9 or int(bcd2, 2) > 9:
        return False
    return True

def main():
    while True:
        bits = input()
        if bits == 'fim': break
        if len(bits) != 8:
            print('tente novamente')
        else:
            bcd1 = bits[0] + bits[1] + bits[2] + bits[3]
            bcd2 = bits[4] + bits[5] + bits[6] + bits[7]
            if bcd(bcd1, bcd2):
                bcd1 = int(bcd1, 2)
                bcd2 = int(bcd2, 2)
                print(str(bcd1) + str(bcd2))
            else:
                print('BCD inválido.')
main()