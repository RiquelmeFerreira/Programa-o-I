l1 = int(input())
l2 = int(input())
l3 = int(input())

if l1 + l2 + l3 == 180:
    if l1 < 90 and l2 < 90 and l3 < 90:
        print('triângulo acutângulo')
    elif l1 == 90 and l2 < 90 and l3 < 90:
        print('triângulo retângulo')
    elif l2 == 90 and l1 < 90 and l3 < 90:
        print('triangulo retângulo')
    elif l3 == 90 and l1 < 90 and l2 < 90:
        print('triângulo retângulo')
    elif l1 > 90 and l1 < 180 and l2 < 90 and l3 < 90:
        print('triângulo obtusângulo')
    elif l2 > 90 and l2 < 180 and l3 < 90 and l1 < 90:
        print('triângulo obtsângulo')
    elif l3 > 90 and l3 < 180 and l1 < 90 and l2 < 90:
        print('triângulo obtusângulo')
else:
    print('triângulo inválido.')