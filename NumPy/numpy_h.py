'''
Percorrendo arrays tridimensionais com NumPy
Formato do array: (2, 4, 3) -> 2 matrizes, 4 linhas, 3 colunas
'''

import numpy as np

array_3d = np.array([[[1, 2, 3],
                      [4, 5, 6],
                      [7, 8, 9],
                      [10, 11, 12]],
                     [[13, 14, 15],
                      [16, 17, 18],
                      [19, 20, 21],
                      [22, 23, 24]]])

# Informações sobre o array 3D
print(f'Formato do array: {array_3d.shape}') 
print(f'Tamanho do array: {array_3d.size}')
print(f'Tamanho de cada elemento: {array_3d.itemsize}')
print(f'Número de bytes do array: {array_3d.nbytes}')
print(f'Tipo de dado dos elementos: {array_3d.dtype}')
print(f'Número de dimensões: {array_3d.ndim}\n')

# 1) Eixo 0: percorre cada matriz do array 3D
for i, matriz in enumerate(array_3d):
    print(f'Matriz {i}:\n{matriz}\n')

# 2) Eixos 0 e 1: percorre cada matriz e, dentro dela, cada linha
for i, matriz in enumerate(array_3d):
    for j, linha in enumerate(matriz):
        print(f'Matriz {i} - Linha {j}: {linha}')
print()

# 3) Eixos 0, 1 e 2: percorre matriz, linha e cada elemento da linha
for i, matriz in enumerate(array_3d):
    for j, linha in enumerate(matriz):
        for k, elemento in enumerate(linha):
            print(f'array_3d[{i}][{j}][{k}] = {elemento}')
print()
