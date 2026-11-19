n = int(input("Quantos números? "))

pares = []
impares = []

for i in range(n):
    numero = int(input("Digite um número: "))
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

pares.sort()                  
impares.sort(reverse=True)  

print("Resultado:", pares + impares)