'''
Programa para gerar e plotar histogramas de diferentes distribuições estatísticas usando NumPy e Matplotlib.
'''
import os
import numpy as np
import matplotlib.pyplot as plt

# Inicializa o gerador de números aleatórios com uma semente fixa para reprodutibilidade
rng = np.random.default_rng(seed=1)
# Gera dados com distribuição Gama. Shape é o parâmetro de forma da distribuição
# scale é o parâmetro de escala da distribuição e size é o número de amostras a serem geradas
dados = rng.gamma(shape=2.0, scale=1.0, size=100_000)
print(dados)

dados1 = dados.copy()
# Plota o histograma dos dados gerados com distribuição Gama. Bins define o número de intervalos do histograma
plt.hist(dados1, bins=100)
plt.show()

# Salva o histograma como uma imagem
# plt.savefig("histograma_gamma.png")

# Gera dados com distribuição Logística. loc é o parâmetro de localização da distribuição
# scale é o parâmetro de escala da distribuição e size é o número de amostras a serem geradas
dados_logistic = rng.logistic(loc=2.0, scale=5.0, size=100_000)
print(dados_logistic)

dados_logistic1 = dados_logistic.copy()
plt.hist(dados_logistic1, bins=100)
plt.show()

# Gera dados com distribuição Normal. loc é o parâmetro de média da distribuição
# scale é o parâmetro de desvio padrão da distribuição e size é o número de amostras a serem geradas
dados_normal = rng.normal(loc=0.0, scale=1.0, size=100_000)
print(dados_normal)

dados_normal1 = dados_normal.copy()
plt.hist(dados_normal1, bins=100)
plt.show()

# Gera dados com distribuição Uniforme. low é o limite inferior da distribuição
# high é o limite superior da distribuição e size é o número de amostras a serem geradas
dados_uniform = rng.uniform(low=0.0, high=1.0, size=100_000)
print(dados_uniform)

dados_uniform1 = dados_uniform.copy()
plt.hist(dados_uniform1, bins=100)
plt.show()