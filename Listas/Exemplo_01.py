nome = "Pedro" # Uma varíavel só armazena um único valor por ves
nome = "Pietro" # Nessa linha, mudamos o valor da variável

nomes = ["Pietro", "Nicolas"] # Quando os valores estão em colchetes, podemos listar vários valores de uma vez. Criamos uma lista

aleatorios = [1.45, 34, "testes"] # Em python podemos listar um numero float, outro inteiro e uma string (texto) também

# Cada item da lista representa um índice. 
# OBS: EM QUALQUER LINGUAGEM DE PROGRAMAÇÃO, O ÍNDICE SEMPRE COMEÇA COM 0, NUNCA COM 1

# --------------------- MANIPULAÇÃO DE LISTAS ----------------------

# criar uma lista
frutas = ["maça", "banana", "abóbora", "tomate", "morango"]

print()
print(frutas) # Somente o nome da lista imprime tudo, inclusive as "aspas"
print()
print(*frutas) # Colocar * antes do nome da lista para imprimir somente os nomes, sem as "aspas"
print()
print(*frutas, sep = ", ") # Colocar a vírgula e o espaço entre cada palavra
print()
print(f"A fruta do índice 2 é {frutas[2]}")
print()

# Adicionar um item NO FIM DA LISTA
frutas.append("Pera") # Append significa "Acrescentar". Ela acrescenta um ou mais itens NO FIM DA LISTA 
print(*frutas, sep = ", ")
print()

# Adicionar um item EM QUALQUER LUGAR DA LISTA
frutas.insert(3, "Carambola")
print(*frutas, sep = ", ")
print()

# Excluir 1 item da lista
frutas.remove("banana") # Usamos "remove" para remover um item pelo "VALOR"
frutas.pop(0) # Usamos "pop" para remover um item pelo "ÍNDICE"
print(*frutas, sep = ", ") 
print()

frutas.sort() # Pegar a lista e colocar em ordem alfabética. Porém, o "sort" prioriza as letras MAIÚSCULAS
print(*frutas, sep = ", ") 
print()

frutas.sort(key = str.lower) # Com esse comando, dizemos basicamente que tudo é MINÚSCULO
print(*frutas, sep = ", ") 
print()

# Quero imprimir a QUANTIDADE de itens da minha lista
print(len(frutas))
print()

# Trabalhando com lista e laço

itens_compra = ["arvore de natal", "bolinhas", "pisca pisca"]

print(*itens_compra, sep = ", ")
print() 

for item in itens_compra : # Pra cada item da lista, o laço "for" coleta o valor da lista (itens_compra) e guarda em uma variável (item). Dessa forma ele consegue imprimir cada item.
    print(item)