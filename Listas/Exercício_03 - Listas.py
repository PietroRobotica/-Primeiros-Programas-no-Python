# 3. Dada a lista [3, 8, 1, 9, 4, 7], crie uma nova lista só com os números maiores que 5 (dica: use for e if).

numeros = [3, 8, 1, 9, 4, 7]
numeros_maiores_5 = []

for itens_da_lista in numeros :
    if itens_da_lista > 5:
        numeros_maiores_5.append(itens_da_lista)
        
print(numeros_maiores_5)


