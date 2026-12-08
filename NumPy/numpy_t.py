'''
Programa de demonstração das funções de embaralhamento e permutação do NumPy
'''
import os
import numpy as np
rng = np.random.default_rng(seed=1)

array = np.arange(0,10) # Gera um array com números de 0 a 9 (exclusivo no final)
print(f'\nArray com arange: ', array) # Exibe o array gerado com arange
array2d = np.arange(0,12).reshape(3,4) # Gera um array 2D com números de 0 a 11
print(f'\nArray 2D com arange e reshape: \n', array2d) # Exibe o array 2D gerado com arange e reshape

rng.shuffle(array2d) # Embaralha as linhas do array 2D
print(f'\nArray 2D após shuffle: \n', array2d.reshape(6,2)) # Exibe o array 2D após o embaralhamento
print(f'\nArray 2D antes de embaralhar colunas: \n', array2d)
rng.shuffle(array2d.T) # Embaralha as colunas do array 2D
print(f'\nArray 2D após embaralhar colunas: \n', array2d)

array_permutada = rng.permutation(array) # Retorna uma nova permutação do array
print(f'\nArray após permutation: ', array_permutada) # Exibe a nova permutação do array
print(f'\nArray após permutation ao longo do eixo 0: \n',rng.permutation(array_permutada,axis=0).reshape(2,5)) # Exibe a permutação ao longo do eixo 0 (linhas)
print(f'\nArray após permutation ao longo do eixo 1: \n',rng.permutation(array_permutada).reshape(2,5)) # Exibe a permutação ao longo do eixo 1 (colunas)

