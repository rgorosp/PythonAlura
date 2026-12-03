'''
Programa que demonstra operações básicas com arrays NumPy.
'''
import os
import numpy as np 

array_a = np.array([1, 3, 5, 7])
array_b = np.array([2, 4, 6, 8])

print("Array concatenado:")
array_c = np.concatenate((array_a, array_b))
print(array_c)

array_d = np.sum((array_a, array_b))
print("\nArray somado:")
print(array_d)

for i, valor in enumerate(range(len(array_a))):
    array_e = array_a[i] + array_b[i]
    print(f"Soma dos elementos na posição {i}: {array_e}")
    array_f = array_a[i] * array_b[i]
    print(f"Produto dos elementos na posição {i}: {array_f}")

print()
print(f'Tamanho do array_a: {array_a.size}')
print(f'Tamanho de cada elemento: {array_a.itemsize}')
print(f'Número de bytes do array: {array_a.nbytes}')
print(f'Tipo de dado dos elementos: {array_a.dtype}')
print(f'Número de dimensões: {array_a.ndim}')
print(f'\nTamanho do array_b: {array_b.size}')
print(f'Tamanho de cada elemento: {array_b.itemsize}')
print(f'Número de bytes do array: {array_b.nbytes}')
print(f'Tipo de dado dos elementos: {array_b.dtype}')
print(f'Número de dimensões: {array_b.ndim}')