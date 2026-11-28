# 24) Faça um programa que imprima na tela a tabuada de 1 a 10.
# Agora, o mesmo exercício de uma maneira mais prática, usando 2 for

print()
print("|****************************|")
print("|     Tabuada de 1 a 10      |")
print("|           Python           |")
print("|   Versão 2 - Usando 2 for  |")
print("|****************************|")
print()
print()

for numero in range(1, 11):
    print(f"Tabuada do {numero}")
    print()

    for i in range(1,11):
        print(f"{numero} x {i} = {numero * i}")
    print()