'''
Manipulação de arrays com NumPy: concatenação, empilhamento e divisão
'''
import os
import numpy as np
import matplotlib.pyplot as plt

# Criando Array 1D     
array_1D = np.arange(0,10)
print(f'array_1D: {array_1D}')
# Criando Array 2D
array_2D_0 = np.arange(0,18).reshape(3,6)
print(f'\narray_2D_0: \n{array_2D_0}')
# Criando Array 2D adicional
array_2D_1 = np.arange(17,35).reshape(3,6)
print(f'\narray_2D_1: \n{array_2D_1}')
# Concatenando Arrays 2D na direção das linhas (axis=0)
array_conc = np.concatenate((array_2D_0, array_2D_1), axis=0)
print(f'\narray_conc: \n{array_conc}')
# Concatenando Arrays 2D na direção das colunas (axis=1)
array_conc_axis1 = np.concatenate((array_2D_0, array_2D_1), axis=1)
print(f'\narray_conc_axis1: \n{array_conc_axis1}')
# Empilhando Arrays 2D na direção das linhas (axis=0)
array_stack_0 = np.stack((array_2D_0, array_2D_1), axis=0)
print(f'\narray_stack_0: \n{array_stack_0}')
print(f'shape: {array_stack_0.shape}')
# Empilhando Arrays 2D na direção das colunas (axis=1)
array_stack_1 = np.stack((array_2D_0, array_2D_1), axis=1)
print(f'\narray_stack_1: \n{array_stack_1}')
print(f'shape: {array_stack_1.shape}')
# Empilhando Arrays 2D na direção das profundidades (axis=-1)
array_stack_depth = np.stack((array_2D_0, array_2D_1), axis=-1)
print(f'\narray_stack_depth: \n{array_stack_depth}')
print(f'shape: {array_stack_depth.shape}')
# Empilhando Arrays 2D verticalmente (vstack)
# obs. Mesma coisa que concatenar na direção das linhas (axis=0)
array_vstack = np.vstack((array_2D_0, array_2D_1))
print(f'\narray_vstack: \n{array_vstack}')
print(f'shape: {array_vstack.shape}')
# Empilhando Arrays 2D horizontalmente (hstack)
# obs. Mesma coisa que concatenar na direção das colunas (axis=1)
array_hstack = np.hstack((array_2D_0, array_2D_1))
print(f'\narray_hstack: \n{array_hstack}')
print(f'shape: {array_hstack.shape}')
# Empilhando Arrays 2D na direção da profundidade (dstack)
# obs. Mesma coisa que stack com axis=-1
array_dstack = np.dstack((array_2D_0, array_2D_1))
print(f'\narray_dstack: \n{array_dstack}')
print(f'shape: {array_dstack.shape}')
# Dividindo array_conc em 2 partes na direção das linhas (axis=0)
# obs. Cada parte terá metade das linhas do array original
array_split = np.split(array_conc, 2, axis=0)
print('\narray_split:')
for i, arr in enumerate(array_split, start=1):
	print(f'Parte {i}:\n{arr}')
print(f'shape: {[arr.shape for arr in array_split]}')