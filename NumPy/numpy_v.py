'''
Processamento e visualização de distribuições Qui-quadrado e Exponencial usando NumPy e Matplotlib.
'''
import os
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Inicializa o gerador de números aleatórios com uma semente fixa para reprodutibilidade
rng = np.random.default_rng(seed=1)

# Gera dados com distribuição Qui-quadrado
dados = rng.chisquare(df=5, size=100_000)
plt.hist(dados, bins=100)
plt.show()

# Cria uma cópia dos dados gerados com distribuição Qui-quadrado
dados1 = dados.copy()
# Gera dados com distribuição Exponencial
dados2 = rng.exponential(scale=1.0, size=100_000)
plt.hist(dados2, bins=100)
plt.show()