'''
Programa para demonstrar o uso do gerador de números aleatórios do NumPy e matplotlib.
'''
import numpy as np, os
import matplotlib.pyplot as plt
# Configuração do gerador de números aleatórios e demonstração de uso.
import matplotlib
print(matplotlib.__version__)

# Criação do gerador de números aleatórios com semente fixa.
rng = np.random.default_rng(seed=1)
print(f'\nRandom Numero: {rng.random()}') # Gera um número aleatório entre 0 e 1
print(f'\n', rng.random(size=10)) # Gera um array 1D com 10 números aleatórios
print(f'\n', rng.random(size=(5,2))) # Gera um array 2D com 5 linhas e 2 colunas de números aleatórios

print(f'\nFunção integers: ', rng.integers(low=0, high=5, size=5)) # Gera um array 1D com 5 números inteiros aleatórios entre 0 e 4. low é inclusivo e high é exclusivo. Size define o tamanho do array.
print(f'\nFunção integers 2D: \n', rng.integers(low=10, high=50, size=(3,3))) # Gera um array 2D com 3x3 números inteiros aleatórios entre 10 e 49. low é inclusivo e high é exclusivo. Size define o tamanho do array.

numeros = np.arange(0,10) # Gera um array com números de 0 a 9 (exclusivo no final)
print(f'\nArray com arange: ', numeros) # Exibe o array gerado com arange

print(f'\n',rng.choice(numeros, size=5)) # Escolhe 5 elementos aleatórios do array numeros
print(f'\n',rng.choice(numeros, size=(3,3))) # Escolhe elementos aleatórios do array numeros para formar um array 2D 3x3
print(f'\nEscolha com substituição: ', rng.choice(numeros, size=5, replace=True)) # Escolhe 5 elementos aleatórios do array numeros com substituição
print(f'\nEscolha sem substituição: ', rng.choice(numeros, size=5, replace=False)) # Escolhe 5 elementos aleatórios do array numeros sem substituição

# Exibe a distribuição de 500 números aleatórios entre 0 e 1.
amostra = rng.random(size=500)
plt.hist(amostra, bins=10, edgecolor="black")
plt.title("Distribuição dos números aleatórios")
plt.xlabel("Valor gerado")
plt.ylabel("Quantidade")
plt.show()
