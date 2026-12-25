import csv
import random
from datetime import datetime, timedelta

random.seed(42)

N_LINHAS_VALIDAS = 85  # + ~15 linhas com erros/duplicatas = ~100 linhas no total

produtos = [
    ("Teclado", 80.0),
    ("Mouse", 45.0),
    ("Monitor", 850.0),
    ("Cabo USB", 15.0),
    ("Webcam", 120.0),
    ("Headset", 150.0),
    ("Mousepad", 25.0),
    ("Hub USB", 60.0),
]

data_inicio = datetime(2026, 10, 1)
linhas = []

# 1. Gera registos válidos
for i in range(N_LINHAS_VALIDAS):
    id_venda = 1001 + i
    produto, preco = random.choice(produtos)
    qtd = random.randint(1, 5)
    data = (data_inicio + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d")
    linhas.append([id_venda, produto, qtd, preco, data])

# 2. Injeta sujidade intencional para testar a pipeline
id_atual = 1001 + N_LINHAS_VALIDAS

# 5 duplicatas exatas
for _ in range(5):
    linhas.append(random.choice(linhas[:N_LINHAS_VALIDAS]).copy())

# 4 produtos vazios/nulos
for _ in range(4):
    _, preco = random.choice(produtos)
    data = (data_inicio + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d")
    linhas.append([id_atual, "", random.randint(1, 3), preco, data])
    id_atual += 1

# 4 quantidades inválidas (0 ou negativa)
for _ in range(4):
    produto, preco = random.choice(produtos)
    qtd_invalida = random.choice([0, -1, -2])
    data = (data_inicio + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d")
    linhas.append([id_atual, produto, qtd_invalida, preco, data])
    id_atual += 1

# 2 preços inválidos (0 ou negativo)
for _ in range(2):
    produto, _ = random.choice(produtos)
    data = (data_inicio + timedelta(days=random.randint(0, 60))).strftime("%Y-%m-%d")
    linhas.append([id_atual, produto, random.randint(1, 3), 0.0, data])
    id_atual += 1

# Embaralha a ordem para ficar realista
random.shuffle(linhas)

# 3. Guarda no vendas.csv
with open("vendas.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id_venda", "produto", "quantidade", "preco_unitario", "data"])
    writer.writerows(linhas)

print(f"Ficheiro 'vendas.csv' gerado com {len(linhas)} linhas!")