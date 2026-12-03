'''
Programa: Demonstração de operações de indexing, slicing e assigning em arrays 3D com NumPy.
'''
import numpy as np

array_3D = np.array([[[1, 2, 3],
                      [4, 5, 6],
                      [7, 8, 9],
                      [10, 11, 12]],
                     [[13, 14, 15],
                      [16, 17, 18],
                      [19, 20, 21],
                      [22, 23, 24]]])

# Profundidade, Linhas, Colunas
print(f"array_3D.shape: {array_3D.shape}")

# Uso do Indexing
print(f"Primeiro elemento da primeira profundidade: {array_3D[0, 0, 0]}")
print(f"Último elemento da última profundidade: {array_3D[-1, -1, -1]}")

# Uso do Slicing
print(f"Primeira profundidade inteira:\n{array_3D[0, :, :]}")
print(f"Última coluna de todas as profundidades:\n{array_3D[:, :, -1]}")
print(f"Última profundidade inteira:\n{array_3D[-1, :, :]}")
print(f"Primeira linha de todas as profundidades:\n{array_3D[:, 0, :]}")

# uso do assigning
print(f"Antes do assigning:\n{array_3D}")
array_3D[0, 0, 0] = 100
print(f"Depois do assigning:\n{array_3D}")
# Assigning em uma fatia
array_3D[0, 0, :] = [101, 102, 103]
print(f"Depois do assigning em uma fatia:\n{array_3D}")
# Assigning em todas as profundidades de uma coluna
array_3D[:, :, -1] = [[201], [202]]
print(f"Depois do assigning em todas as profundidades de uma coluna:\n{array_3D}")