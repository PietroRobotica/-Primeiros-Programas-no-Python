# 2. Crie um dicionário de um produto (nome, preço, estoque). Aumente o preço em 10% e adicione a chave "categoria".

produto = {"Nome": "GTA6", "Preço": 450, "Estoque": 100}

# Aumente o preço em 10%
produto["Preço"] = round(produto["Preço"]) * 1.10

print(produto["Preço"])

# Adicione a chave "categoria"
produto["categoria"] = "Jogo"

print(produto)

for chave, valor in produto.items():
    print(chave, "->" , valor)