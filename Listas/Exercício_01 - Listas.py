# Crie uma lista com 5 frutas. Adicione mais uma no final, remova a segunda e mostre a lista final.

frutas = ["Abacaxi", "Mamão", "Banana", "Melancia", "Coco"]
print(*frutas, sep = ", ") 
print()

# Adicionar um item NO FIM DA LISTA
frutas.append("Manga") # Append significa "Acrescentar". Ela acrescenta um ou mais itens NO FIM DA LISTA 
print(*frutas, sep = ", ")
print()

# Excluir 1 item da lista
frutas.remove("Mamão") # Usamos "remove" para remover um item pelo "VALOR"
print(*frutas, sep = ", ") 
print()