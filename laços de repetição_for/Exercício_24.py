# 24) Faça um programa que imprima na tela a tabuada de 1 a 10.
# Tem 2 maneiras de fazer. A seguir está usando apenas 1 for

print()
print("|****************************|")
print("|     Tabuada de 1 a 10      |")
print("|           Python           |")
print("|   Versão 1 - Apenas 1 for  |")
print("|****************************|")
print()

for numero in range(1, 11):
    print(f"Tabuada do {numero}")
    print()
    
    print(f"{numero} x 1 = {numero * 1}")
    print(f"{numero} x 1 = {numero * 2}")
    print(f"{numero} x 1 = {numero * 3}")
    print(f"{numero} x 1 = {numero * 4}")
    print(f"{numero} x 1 = {numero * 5}")
    print(f"{numero} x 1 = {numero * 6}")
    print(f"{numero} x 1 = {numero * 7}")
    print(f"{numero} x 1 = {numero * 8}")
    print(f"{numero} x 1 = {numero * 9}")
    print(f"{numero} x 1 = {numero * 10}")
    print()
