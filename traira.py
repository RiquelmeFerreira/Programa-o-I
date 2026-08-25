seq = input().split()

for i in range(len(seq)):
    seq[i] = int(seq[i])
for i in range(len(seq)-1):
    if seq[i+1] <= seq[i]:
        print(f'{seq[i+1]} (posição {i+1})')
        break
else:
    print('Sem traíra.')