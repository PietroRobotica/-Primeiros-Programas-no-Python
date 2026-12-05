import random


receitas = {
    "Macarronada": ["macarrão","molho de tomate", "queijo"],
    "Lasanha": ["Massa de lasanha", "peito de peru", "queijo", "molho de tomate"],
    "Estrogonofe de frango": ["Frango", "molho de tomate", "maionese", "ketchup", "mostarda", "batata-palha"]
    
}

# FUNÇÃO 01: SORTEAR OS PRATOS CONFORME O NÚMERO DE DIAS
# Criando a minha função 

def sortear_cardapio(dias):
    # random.sample -> sorteia sem repetir
    # list(receitas) -> pega apenas as CHAVES da "receita"
    return random.sample(list(receitas), dias)

# FUNÇÃO 02: PEGAR O CARDÁPIO GERADO/SORTEADO E SALVAR EM UM .txt (bloco de notas)

def salvar(cardapio):
    with open("semana.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("CARDAPIO DA SEMANA\n") # O comando "\n" pula pra linha de baixo

        for prato in cardapio:
            arquivo.write(f"Prato: {prato} \n")


try: 
    dias_inseridos = int(input("Quantos dias vamos planejar?"))

    # usando minha função sortear cardapio:
    sortear_cardapio(dias_inseridos)

    salvar()


except ValueError:
    print("Algo deu errado 😞😞😞")