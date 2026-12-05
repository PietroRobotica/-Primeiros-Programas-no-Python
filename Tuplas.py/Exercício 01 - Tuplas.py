# 1. Crie uma tupla com as coordenadas (latitude, longitude) de uma cidade, desempacote em duas variáveis e mostre cada uma. Depois tente mudar um valor e explique o erro que aparece.

import os # Biblioteca
os.system("cls" if os.name == "nt" else "clear") # Comando para limpar a tela no python

# 1. Criação da tupla com (latitude, longitude) — ex: São Paulo
coordenadas = (-23.5505, -46.6333)

# 2. Desempacotamento em duas variáveis
latitude, longitude = coordenadas # Determina que "latitude" = coordenadas[0] e "longitude" = coordenadas[1]

# 3. Exibição de cada variável
print(f"Latitude: {latitude}")
print(f"Longitude: {longitude}")

# 4. Tentativa de alterar um valor (vai gerar erro)
coordenadas[0] = -22.9068

# Vai dar erro porque as tuplas são CONSTANTES

 