'''
Programa uso do NumPy
'''
import numpy as np

array_a = np.array([1, 2, 3, 4])

for i, valor in enumerate(array_a, start=0):
    print(f'Indice: {i} - Valor: {valor}')

print(f'Identificação: {id(array_a)} - Tipo: {type(array_a)}')

array_a = np.append(array_a, 5)

for i, valor in enumerate(array_a):
    print(f'Indice: {i} - Valor: {valor}')

print(f'\nIdentificação: {id(array_a)} - Tipo: {type(array_a)}')
print(f'Tamanho do array: {array_a.size}')
print(f'Tamanho de cada elemento: {array_a.itemsize}')
print(f'Número de bytes do array: {array_a.nbytes}')
print(f'Tipo de dado dos elementos: {array_a.dtype}')
print(f'Número de dimensões: {array_a.ndim}')
