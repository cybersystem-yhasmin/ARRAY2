TAM = 20
v1 = []
v2 = []

print("Digite os valores do primeiro vetor:")
for i in range(TAM):
    v1.append(int(input(f"v1[{i}]: ")))

print("Digite os valores do segundo vetor:")
for i in range(TAM):
    v2.append(int(input(f"v2[{i}]: ")))

diferenca = []
soma = []
produto = []

for i in range(TAM):
    diferenca.append(v1[i] - v2[i])
    soma.append(v1[i] + v2[i])
    produto.append(v1[i] * v2[i])

print("Diferença: ", diferenca)
print("Soma: ", soma)
print("Multiplicação: ", produto)