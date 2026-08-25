alunos = input().split()
notas = input().split()

for i in range(len(notas)):
    notas[i] = float(notas[i])
   
media_alunos = []
for i in range(0, len(notas), 2):
    media = (notas[i] + notas[i + 1]) / 2
    media_alunos.append(media)

soma_notas = 0 
for elem in media_alunos:
    soma_notas+= elem
    media_turma = soma_notas / len(media_alunos)
    
for i in range(len(alunos)):
    if media_alunos[i] < media_turma:
        aluno = alunos[i]
        print(f'- {notas[i*2]} {notas[i*2+1]} ({media_alunos[i]:.1f}) {aluno}')
    

print(f'> media turma: {media_turma:.2f}')