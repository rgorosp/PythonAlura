'''
Programa de manipulação de arrays com NumPy (tile e pad)
Este programa demonstra como usar as funções tile e pad do NumPy para manipular arrays.
'''
import os
import numpy as np
import matplotlib.pyplot as plt

array_1D = np.random.choice(10, size=10, replace=False)
array_2D = np.random.choice(18, size=(3, 6), replace=False)

# Função de manipulação de arrays (tile) - Repete os arrays em diferentes dimensões
# array_1D será repetido 2 vezes
# array_2D será repetido 2 vezes em cada dimensão
# array_3D será criado a partir do array_2D reshaped para 3x4x6
def tile_():
    global array_1D, array_2D, array_3D
    array_1D = np.tile(array_1D, 2)
    array_2D = np.tile(array_2D, (2, 2))
    array_3D = array_2D.reshape(3, 4, 6)

# Função de manipulação de arrays (pad) - Adiciona padding aos arrays em diferentes dimensões
# array_1D será preenchido com -1 nas bordas
# array_2D será preenchido com -2 nas bordas
# array_3D será preenchido com -3 nas bordas
def pad_():
    global array_1D, array_2D, array_3D, array_1D_p, array_2D_p, array_3D_p
    array_1D_p = np.pad(array_1D, (2, 2), mode='constant', constant_values=-1)
    array_2D_p = np.pad(array_2D, ((1, 1), (2, 2)), mode='constant', constant_values=-2)
    array_3D_p = np.pad(array_3D, ((1, 1), (1, 1), (1, 1)), mode='constant', constant_values=-3)

if __name__ == "__main__":
    tile_()
    print(f'Array 1D: {array_1D}')
    print(f'Array 2D: \n{array_2D}')
    print(f'Array 3D: \n{array_3D}')
    pad_()
    print(f'Array 1D após pad: {array_1D_p}')
    print(f'Array 2D após pad: \n{array_2D_p}')
    print(f'Array 3D após pad: \n{array_3D_p}')
    plt.show()
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 3, 1)
    plt.title('Array 1D após pad')
    plt.imshow(array_1D_p.reshape(1, -1), cmap='viridis', aspect='auto')

    plt.subplot(1, 3, 2)
    plt.title('Array 2D após pad')
    plt.imshow(array_2D_p, cmap='viridis', aspect='auto')

    plt.subplot(1, 3, 3)
    plt.title('Array 3D após pad (slice 0)')
    plt.imshow(array_3D_p[0], cmap='viridis', aspect='auto')

    plt.tight_layout()
    plt.show()
