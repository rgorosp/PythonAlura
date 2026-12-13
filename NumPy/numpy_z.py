'''
'''
import os 
import numpy as np
import matplotlib.pyplot as plt

# Criando um array unidimensional
array_1D = np.arange(0,18)
print(f'array_1D: \n{array_1D}')

# Expandindo para um array bidimensional
array_2D = np.expand_dims(array_1D, axis=0)
print(f'array_2D (expand_dims axis=0): \n{array_2D.reshape(3,6)}')
print(f'shape axis=0: {array_2D.shape}\n')

# Flipando os arrays
print(f'\nUnidimensional flipped: \n',np.flip(array_1D))
print(f'\nBidimensional flipped: \n',np.flip(array_2D.reshape(3,6)))

# Resize para (3,3) e (3,6) já estão feitos
# Parametro resize: cria um novo array com o tamanho especificado, repetindo os elementos se necessário
print(f'\nParametro resize (3,3): \n',np.resize(array_1D, (3,3)))
print(f'\nParametro resize (3,6): \n',np.resize(array_1D, (3,6)))
# Exemplo de resize em três dimensões
array_3D = np.resize(array_1D, (3, 3, 2))
print(f'\nParametro resize em 3 dimensões (3,3,2): \n{array_3D}')
print(f'shape em 3 dimensões: {array_3D.shape}')


