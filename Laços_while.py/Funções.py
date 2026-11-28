# definição das funções

# Uma função serve para você escrever um comando, mas só executa quando vc quiser que executa

# Crie uma função com nome que você quiser que printe qualquer coisa
# logo em seguida você deverá chamar esta função

def minha_funcao():
    print("Eu sou uma nova função")
    print()

def saudacao():
    print("Olá")
    print()


def nome_completo(nome, sobrenome):
    print(f"Nome: {nome}")
    print(f"Sobrenome: {sobrenome}")
    print(f"Nome Completo: {nome} {sobrenome}")
    print()

def dobro(n): # Função que recebe um número
    print(f"Dobro de {n} é {n * 2}")
    return n * 2

# função com retorno
def devolve_livro(livro):
    return f"Devolução: {livro}"

# Executando as funções
saudacao()
minha_funcao()
nome_completo("Pietro", "Fantato Civali")
dobro(50)

devolucao = devolve_livro("Ação sob Fogo")
# print(devolucao)
