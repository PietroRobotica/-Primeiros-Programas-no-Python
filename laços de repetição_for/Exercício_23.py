# 23) Faça um programa que imprima na tela a tabuada de um número qualquer escolhido pelo usuário.

print()
print("|************************|")
print("|    Programa Tabuada    |")
print("|         Python         |")
print("|************************|")
print()

numero = int(input("Digite um número de 1 a 10: "))
print(f"A tabuada do {numero} é: ")
print()

for x in range(1, 11):
    print(f"{numero} x {x} = {numero * x}")

print()
 

