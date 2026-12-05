# 3. Crie uma agenda (dicionário) com 3 contatos (nome → telefone). Peça um nome ao usuário e mostre o telefone; se não existir, mostre "Contato não encontrado" (dica: use .get()).

agenda = {
    "Ana" : "11 99999-9999",
    "Gustavo" : "11  88888-8888",
    "Heitor" : "11 77777-7777"
}

nome = input("Insira o nome de um usuário:")

telefone = agenda.get(nome, "Contato não encontrado 😞😞😞")

print(telefone)