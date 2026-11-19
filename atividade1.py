notas = []
for i in range(10):
    notas.append(float(input(f"Nota do aluno {i + 1}: ")))

media = sum(notas) / len(notas)
acima = 0
for nota in notas:
    if nota > media:
        acima += 1

maior = notas[0]
for nota in notas:
    if nota > maior:
        maior = nota

posicoes = []
for i in range(len(notas)):
    if notas[i] == maior:
        posicoes.append(i + 1)  # posição "humana" (1 a 10)

print(f"a) Média da turma: {media:.2f}")
print(f"b) Alunos acima da média: {acima}")
print(f"c) Maior nota: {maior}")
print(f"d) Posições da maior nota: {posicoes}")