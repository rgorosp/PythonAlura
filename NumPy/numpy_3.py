'''
Programa demonstrando operações com arrays 2D usando NumPy
'''
import os
import numpy as np
import matplotlib.pyplot as plt

# Cria um array 2D de valores de 0 a 1 com passo 0.1 e reshape para 2x5
array = np.arange(0, 1, step=0.1).reshape(2, 5)
print(f'Array 2D:\n{array}')

# Cria um array 2D de valores de 1 a 2 com passo 0.1 e reshape para 2x5
array_0 = np.arange(1, 2, step=0.1).reshape(2,5)
print(f'Array 2D:\n{array_0}')

# Concatena os dois arrays 2D ao longo do eixo 0 (linhas)
array_concat = np.concatenate((array, array_0), axis=0)
print(f'Array concatenado:\n{array_concat}')

# Empilha os dois arrays 2D ao longo do eixo 0 (novo eixo)
array_stack = np.stack((array, array_0), axis=0)
print(f'Array empilhado:\n{array_stack}')

# Expande a dimensão do array concatenado ao longo do eixo 0 (novo eixo)
array_expand = np.expand_dims(array_concat, axis=0)
print(f'Array com dimensão expandida:\n{array_expand}')

# Inverte o array concatenado ao longo do eixo 0 (linhas)
array_flip = np.flip(array_concat, axis=0)
print(f'Array invertido ao longo do eixo 0:\n{array_flip}')

# Redimensiona o array concatenado para 3x5
array_resize = np.resize(array_concat, (3, 5))
print(f'Array redimensionado:\n{array_resize}')

# Insere uma nova linha no array concatenado na posição 1 (segunda linha)
array_insert = np.insert(array_concat, 1, values=np.array([[9, 9, 9, 9, 9]]), axis=0)
print(f'Array com elemento inserido:\n{array_insert}')

# Deleta a segunda linha do array concatenado
array_delete = np.delete(array_concat, 1, axis=0)
print(f'Array com elemento deletado:\n{array_delete}')

# Adiciona uma nova linha ao final do array concatenado
array_append = np.append(array_concat, np.array([[9, 9, 9, 9, 9]]), axis=0)
print(f'Array com elemento adicionado:\n{array_append}')

# Adiciona uma nova coluna ao final do array concatenado
array_append_col = np.append(array_concat, np.array([[9], [9], [9], [9]]), axis=1)
print(f'Array com coluna adicionada:\n{array_append_col}')

plt.imshow(array_append_col, cmap='viridis', interpolation='none')
plt.colorbar()
plt.show()

