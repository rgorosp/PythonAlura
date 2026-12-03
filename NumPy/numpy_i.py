'''
'''
import numpy as np

array_1D = np.array([1, 2, 3, 4])
array_2D = np.array([[1, 2, 3, 4],
                     [5, 6, 7, 8]])

# Criando arrays de zeros com a mesma forma dos arrays existentes
print(f'Array de zeros com a mesma forma do array_1D:\n{np.zeros(array_1D.shape)} Tipo: {np.zeros(array_1D.shape).dtype}')
print(f'Array de zeros com a mesma forma do array_2D:\n{np.zeros(array_2D.shape)} Tipo: {np.zeros(array_2D.shape).dtype}')

# Criando arrays de ones com a mesma forma dos arrays existentes
print(f'\nArray de ones com a mesma forma do array_1D:\n{np.ones(array_1D.shape)} Tipo: {np.ones(array_1D.shape).dtype}')
print(f'Array de ones com a mesma forma do array_2D:\n{np.ones(array_2D.shape)} Tipo: {np.ones(array_2D.shape).dtype}')

# Criando arrays preenchidos com um valor específico com a mesma forma dos arrays existentes
print(f'\nArray preenchido com 7 com a mesma forma do array_1D:\n{np.full(array_1D.shape, 7)} Tipo: {np.full(array_1D.shape, 7).dtype}')
print(f'Array preenchido com 7 com a mesma forma do array_2D:\n{np.full(array_2D.shape, 7)} Tipo: {np.full(array_2D.shape, 7).dtype}')

# Criando arrays vazios com a mesma forma dos arrays existentes
print(f'\nArray vazio com a mesma forma do array_1D:\n{np.empty(array_1D.shape)} Tipo: {np.empty(array_1D.shape).dtype}')
print(f'Array vazio com a mesma forma do array_2D:\n{np.empty(array_2D.shape)} Tipo: {np.empty(array_2D.shape).dtype}')

# Criando matrizes identidade
# A função np.eye cria uma matriz identidade de tamanho NxN por padrão, ou NxM se especificado.
print(f'\nMatriz identidade 4x4:\n{np.eye(4)} Tipo: {np.eye(4).dtype}')
print(f'Matriz identidade 2x3:\n{np.eye(N = 2, M = 3)} Tipo: {np.eye(N = 2, M = 3).dtype}')

# Criando matrizes identidade usando np.identity. A diferença principal é que np.identity cria apenas matrizes quadradas, e a diagonal principal é preenchida com 1s.
print(f'\nMatriz identidade 4x4 usando np.identity:\n{np.identity(4)} Tipo: {np.identity(4).dtype}')

# Criando arrays usando np.arange
# A função np.arange cria arrays com valores em um intervalo especificado, com um passo definido.
print(f'\nArray com valores de 0 a 9 usando np.arange:\n{np.arange(10)} Tipo: {np.arange(10).dtype}')
print(f'Array com valores de 5 a 14 usando np.arange:\n{np.arange(5, 15)} Tipo: {np.arange(5, 15).dtype}')
print(f'Array com valores de 0 a 9 com passo 2 usando np.arange:\n{np.arange(0, 10, 2)} Tipo: {np.arange(0, 10, 2).dtype}')
print(f'Array com valores de 0 a 9 com passo 3 usando np.arange:\n{np.arange(20, 10, -2)} Tipo: {np.arange(20, 10, -2).dtype}')
print(f'Array com valores de 10 a 20 com passo 0.25 usando np.arange:\n{np.arange(10, 20, 0.25)} Tipo: {np.arange(10, 20, 0.25).dtype}')

# Criando arrays usando np.linspace
# A função np.linspace cria arrays com um número especificado de valores igualmente espaçados entre um intervalo definido.
print(f'\nArray com 5 valores igualmente espaçados entre 0 e 1 usando np.linspace:\n{np.linspace(0, 1, 5)} Tipo: {np.linspace(0, 1, 5).dtype}')

# Criando arrays usando np.logspace
# A função np.logspace cria arrays com um número especificado de valores igualmente espaçados em uma escala logarítmica entre um intervalo definido.
print(f'\nArray com 5 valores igualmente espaçados entre 10^0 e 10^2 usando np.logspace:\n{np.logspace(0, 2, 5)} Tipo: {np.logspace(0, 2, 5).dtype}')

# Criando arrays usando np.geomspace
# A função np.geomspace cria arrays com um número especificado de valores igualmente espaçados em uma escala geométrica entre um intervalo definido.
print(f'\nArray com 4 valores igualmente espaçados entre 10^0 e 10^3 usando np.geomspace:\n{np.geomspace(1, 1000, 4)} Tipo: {np.geomspace(1, 1000, 4).dtype}')
