opcao = -1 # A variável "opcao" = -1 só pra ser diferente de 0 e o while começar a executar desde o começo, mas poderia ser qualquer outro N° diferente de 0 

import os # Biblioteca
os.system("cls" if os.name == "nt" else "clear") # Comando para limpar a tela no python

while opcao != 0 : # Enquanto opção for diferente de 0...
    print()
    print("Menu")
    print()
    print("Projeto CALCULADORA: ")
    print("Digite 1 se quiser somar 2 números")
    print("Digite 2 se quiser subtrair 2 números")
    print("Digite 3 se quiser multiplicar 2 números")
    print("Digite 4 se quiser dividir 2 números")
    print("Digite 0 para sair")
    print()

    opcao = int(input("Digite uma opção: "))

    if opcao == 1 : # Soma

        print()
        print("Vamos somar 2 números") 
        
        n1 = float(input("Digite o 1° número: "))
        n2 = float(input("Digite o 2° número: ")) 
        print() 
         
        resultado = n1 + n2
        print(f" O resultado é: {resultado}")


    elif opcao == 2 : # Subtração

        print()
        print("Vamos subtratir 2 números")
        
        n1 = float(input("Digite o 1° número: "))
        n2 = float(input("Digite o 2° número: "))  
        print()
                 
        resultado = n1 - n2
        print(f" O resultado é: {resultado}")


    elif opcao == 3 : # Multiplicação

        print()
        print("Vamos multiplicar 2 números")

        n1 = float(input("Digite o 1° número: "))
        n2 = float(input("Digite o 2° número: ")) 
        print() 
         
        resultado = n1 * n2
        print(f" O resultado é: {resultado}")


    elif opcao == 4 : # Divisão

        print()
        print("Vamos dividir 2 números")
        
        n1 = float(input("Digite o 1° número: "))
        n2 = float(input("Digite o 2° número: ")) 

        if n2 == 0 :

            print()
            print("Não pode dividir por zero")

        else :

            resultado = n1 / n2
            print(f" O resultado é: {resultado}")

                 
        
             