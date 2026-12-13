'''
Programa para demonstrar o uso de np.expand_dims com arrays 2D
'''
import os 
import numpy as np
import matplotlib.pyplot as plt

# Criando um array 2D
array_2D = np.arange(0,18).reshape(3,6)
print(f'array_2D: \n{array_2D}')
# Expandindo dimensões do array 2D na direção das linhas (axis=0)
array_2D_ = np.expand_dims(array_2D, axis=0)
print(f'array_2D_ (expand_dims axis=0): \n{array_2D_}')
print(f'shape axis=0: {array_2D_.shape}\n')
# Expandindo dimensões do array 2D na direção das colunas (axis=1)
array_2D_ = np.expand_dims(array_2D, axis=1)
print(f'array_2D_ (expand_dims axis=1): \n{array_2D_}')
print(f'shape axis=1: {array_2D_.shape}\n')
# Expandindo dimensões do array 2D na direção da profundidade (axis=-1)
array_2D_ = np.expand_dims(array_2D, axis=-1)
print(f'array_2D_ (expand_dims axis=-1): \n{array_2D_}')
print(f'shape axis=-1: {array_2D_.shape}\n')

# Observação: expand_dims é útil para adicionar uma nova dimensão ao array, o que pode ser necessário para operações de broadcasting ou para compatibilidade com funções que esperam arrays de dimensões específicas.

