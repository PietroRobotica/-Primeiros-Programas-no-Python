# Criar um menu de opções

# Escolha uma opção:

    # 1) Soma total
    # 2) Tabuada

# Desenha o Menu

import os # Biblioteca
os.system("cls" if os.name == "nt" else "clear") # Comando para limpar a tela no python

print()
print("|****************************|")
print("|       Menu de opções       |")
print("|           Python           |")
print("|    Escolher opção 1 ou 2   |")
print("|****************************|")
print()
print()

print("Escolha uma opção")
print("\t 1) Soma Total")
print("\t 2) Tabuada")
opcao = int(input("Opção: "))

if opcao == 1 :
    print("Você escolheu a opção 1 ")
    total = 0

    for x in range(1,3) :
        n = int(input("Digite um número: "))

        total = total + n

    print(f"Soma total: {total}")

else :
    print("Você escolheu a opção 2")
    print()

    for numero in range(1, 11):
        print(f"Tabuada do {numero}")
        print()

        for i in range(1,11):
            print(f"{numero} x {i} = {numero * i}")
   
