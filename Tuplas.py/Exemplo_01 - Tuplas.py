import os # Biblioteca
os.system("cls" if os.name == "nt" else "clear") # Comando para limpar a tela no python

lista = [643, 84.0, "shfshd"]

tuplas = () # São informações constantes 
data_nascimento = (5, 5, 2010)
 
print(f"Data de nascimento: {data_nascimento}")
print()

# Desempacotar a tupla
dia, mes, ano = data_nascimento # Classificando cada ÍNDICE da tupla

print(f"O Pietro nasceu em: {dia}/{mes}/{ano}")
print()

# --------------------- DICIONÁRIO -----------------------

nomes = ["Pietro", "Leandro", "Deyse"]

# Dicionário
aluno = {"Nome": "Pietro", "Idade": 16, "Nota": 10}
aluna = {"Nome": "Deyse", "Idade": 47, "Nota": 10.5}

print(aluna.get("Idade")) # O get serve para consultar alguma informação
print(aluno.items()) # Seleciona todos os itens de "aluno"
print()

for chave, valor in aluno.items(): # Um comando para imprimir as informações de uma forma mais bacana
    print(chave, "->" , valor)
    print()


alunos = [ # Lista de Dicionário 
{"Nome": "Pietro", "Idade": 16, "Nota": 10}, # Um Dicionário
{"Nome": "Deyse", "Idade": 47, "Nota": 10.5},
{"Nome": "Leandro", "Idade": 51, "Nota": 12},
{"Nome": "Thiago", "Idade": 16, "Nota": 9.9}

]

for i in alunos: 
    print(i["Nome"], "tirou a nota: ", i["Nota"])
 