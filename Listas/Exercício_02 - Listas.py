# 2. Peça ao usuário 4 números, guarde numa lista e mostre a soma.
lista = []

for valor in range (4) :
    numero = float(input("Digite 1 Número:"))
    lista.append(numero)  # adiciona na lista a cada volta

soma = sum(lista)  # soma todos os itens guardados na lista

print()
print("A lista é:", lista)
print(f"A soma dos números é: {soma}")
print()