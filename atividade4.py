n = int(input("Número de alunos (n): "))
k = int(input("Número de provas (k): "))

pesos = []
for j in range(k):
    pesos.append(float(input(f"Peso da prova {j + 1}: ")))

notas = []
for i in range(n):
    linha = []
    for j in range(k):
        linha.append(float(input(f"Nota do aluno {i + 1} na prova {j + 1}: ")))
    notas.append(linha)

soma_pesos = sum(pesos)

print("\nMédia ponderada por aluno:")
for i in range(n):
    soma = 0
    for j in range(k):
        soma += notas[i][j] * pesos[j]
    print(f"Aluno {i + 1}: {soma / soma_pesos:.2f}")

print("\nMédia da classe por prova:")
for j in range(k):
    soma = 0
    for i in range(n):
        soma += notas[i][j]
    print(f"Prova {j + 1}: {soma / n:.2f}")