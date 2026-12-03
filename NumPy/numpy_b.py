'''
Programa uso do NumPy com diferentes tipos de dados
'''
import os
import numpy as np

array_a = np.array([1, 3.5, 'a', True, 10])

for i, valor in enumerate(array_a):
    print(f'Index: {i} - Valor: {valor} - Tipo: {type(valor)}' )

print("\nApós adicionar 'Cartão':")

array_a = np.append(array_a, 'Cartão')

for i, valor in enumerate(array_a):
    print(f'Index: {i} - Valor: {valor} - Tipo: {type(valor)}' )

print(f'\nTamanho do array: {array_a.size}')
print(f'Tamanho de cada elemento: {array_a.itemsize}')
print(f'Número de bytes do array: {array_a.nbytes}')
print(f'Tipo de dado dos elementos: {array_a.dtype}')
print(f'Número de dimensões: {array_a.ndim}')

