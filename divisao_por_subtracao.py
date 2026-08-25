numbers = input().split()
num1 = int(numbers[0])
num2 = int(numbers[1])
q = num1 // num2
while True:
    sub = abs(num1 - num2)
    print(f'{num1} - {num2} = {sub}')
    num1 = sub
    if num1 < num2:
        print(f'{num1} - {num2} < 0')
        break
print('===')
print(f'quociente = {q}')
print(f'resto = {num1}')