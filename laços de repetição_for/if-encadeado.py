# Menu de opções:
# Dirigir o próprio veículo
# Carona
# Ir à pé

import os # Biblioteca
os.system("cls" if os.name == "nt" else "clear") # Comando para limpar a tela no python

print()
print("|****************************|")
print("|       Menu de opções       |")
print("|           Python           |")
print("| Escolher entre opção 1 a 5 |")
print("|****************************|")
print()
print()

print("Menu:")
print("\t 1) Carro próprio")
print("\t 2) Uber")
print("\t 3) Carona")
print("\t 2) Bicicleta")
print("\t 2) Ir à pé")
opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você decidiu ir Dirigindo ")

if opcao == 2 :
    print("Você decidiu ir de Uber ")

if opcao == 3 :
    print("Você decidiu ir de Carona ")

if opcao == 4 :
    print("Você decidiu ir de Bicicleta ")

if opcao == 5 :
    print("Você decidiu ir à pé ")