import pandas as pd
import numpy as np
import random

# Definindo a semente
np.random.seed(42)

# Datas
datas = pd.date_range(start="2024-01-01", end="2024-06-30")

# Produtos simulados
produtos = [
    {"nome": "Shampoo X", "categoria": "Higiene"},
    {"nome": "Condicionador Y", "categoria": "Higiene"},
    {"nome": "Sabonete Z", "categoria": "Higiene"},
    {"nome": "Creme Facial", "categoria": "Cosmético"},
    {"nome": "Protetor Solar", "categoria": "Cosmético"}
]

# Função para simular uma linha por produto por dia
linhas = []
for data in datas:
    feriado = 1 if data.dayofweek in [6] and random.random() < 0.1 else 0  # simula feriado aos domingos, às vezes
    for p in produtos:
        preco_base = np.random.uniform(8, 40)
        campanha_ativa = np.random.choice([0, 1], p=[0.7, 0.3])
        preco = round(preco_base * (0.8 if campanha_ativa else 1), 2)
        estoque = np.random.randint(50, 500)
        
        # Simula vendas com base em campanha, feriado, preço e sazonalidade
        vendas = int(
            np.random.normal(30, 5)
            + (10 if campanha_ativa else 0)
            - (5 if preco > 30 else 0)
            + (5 if feriado == 1 else 0)
            + np.random.randint(-3, 3)
        )
        vendas = max(0, vendas)  # sem vendas negativas
        
        linhas.append({
            "data": data,
            "produto": p["nome"],
            "categoria": p["categoria"],
            "preco_unitario": preco,
            "campanha_ativa": campanha_ativa,
            "feriado": feriado,
            "estoque": estoque,
            "vendas": vendas
        })

df = pd.DataFrame(linhas)

# Adiciona coluna de dia da semana
df["dia_da_semana"] = df["data"].dt.day_name()

# Visualiza o início
print(df.head())
df.to_csv("data/dataset_vendas_sintetico.csv", index=False)
