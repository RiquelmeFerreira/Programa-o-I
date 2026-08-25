num = int(input())
n1 = 0
n2 = 1

while n1 < num:
    n3 = n1 + n2
    n1 = n2
    n2 = n3

if n1 == num:
    print(f'{num} é um fibonnacci')
else:
    print(f'{num} não é um fibonnacci')    