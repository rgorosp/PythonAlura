'''
Exemplo de geração e visualização de distribuições Beta e Binomial usando NumPy e Matplotlib.
'''
import os
import numpy as np
import matplotlib
matplotlib.rcParams.update({'font.size': 12}) # Atualiza o tamanho da fonte padrão do Matplotlib
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=1)

dados = rng.beta(a=1, b=100, size=100_000)
# print(f'\nDados gerados com distribuição Beta: \n', dados.reshape(2,5))
plt.hist(dados) # Plota o histograma dos dados gerados com distribuição Beta
plt.show() # Exibe o histograma dos dados gerados com distribuição Beta

dados1 = dados.copy() # Cria uma cópia dos dados gerados com distribuição Beta
plt.hist(dados1, bins=100) # Plota o histograma dos dados copiados com distribuição Beta
plt.show() # Exibe o histograma dos dados copiados com distribuição Beta

binomial = rng.binomial(n=10, p=0.25, size=100_000) # Gera dados com distribuição Binomial
plt.hist(binomial) # Plota o histograma dos dados gerados com distribuição Binomial
plt.show() # Exibe o histograma dos dados gerados com distribuição Binomial

binomial1 = binomial.copy() # Cria uma cópia dos dados gerados com distribuição Binomial
fig, ax = plt.subplots(figsize=(10, 6)) # Cria a figura com tamanho maior
bins = np.arange(binomial1.min() - 0.5, binomial1.max() + 1.5, 1) # Um bin por valor inteiro, centralizado nele
ax.hist(binomial1, bins=bins, rwidth=0.85, color="#54B04C", edgecolor='black', linewidth=1.5, alpha=0.9) # Barras largas com borda branca
ax.set_xticks(range(binomial1.min(), binomial1.max() + 1)) # Um rótulo para cada valor possível
ax.set_title('Distribuição Binomial (n=10, p=0.25)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Número de sucessos', fontsize=11)
ax.set_ylabel('Frequência', fontsize=11)
ax.grid(axis='y', linestyle='--', alpha=0.4) # Grade horizontal discreta
ax.set_axisbelow(True) # Grade fica atrás das barras
ax.spines[['top', 'right']].set_visible(False) # Remove as bordas de cima e da direita
plt.tight_layout()
plt.show() # Exibe o histograma dos dados copiados com distribuição Binomial

