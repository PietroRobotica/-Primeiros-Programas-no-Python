opcao = -1 # A variável "opcao" = -1 só pra ser diferente de 0 e o while começar a executar desde o começo, mas poderia ser qualquer outro N° diferente de 0 

while opcao != 0 : # Enquanto opção for diferente de 0...
    print("Menu")

    print("\t 1) Opção 1 ")
    print("\t 2) Opção 2 ")
    print("\t 3) Opção 3 ")
    print("\t 4) Opção 4 ")
    print("\t 5) Opção 5 ") 
    print()

    opcao = int(input("Digite uma opção: "))

    if opcao == 1 : 
        print("Foi digitado opção 1")

    if opcao == 2 : 
            print("Foi digitado opção 2")

    if opcao == 3 : 
            print("Foi digitado opção 3")

    if opcao == 4 : 
            print("Foi digitado opção 4")

    if opcao == 5 : 
            print("Foi digitado opção 5") 
         
     

    # Obs: Se vc quiser mudar o nome da variável em todos os lugares ao mesmo tempo, basta selecionar a primeira e apertar Ctrl + d quantas vezes quiser