'''
Programa para demonstrar o uso de funções do NumPy para encontrar índices de elementos não nulos em arrays 2D e 3D e visualizar os dados 2D com um gráfico de dispersão
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo NumPy para operações com arrays
import matplotlib.pyplot as plt # Importa o módulo Matplotlib para plotagem de gráficos
from inspect import getdoc # Importa a função getdoc para obter a documentação de funções

rng = np.random.default_rng(seed=60) # Cria um gerador de números aleatórios do NumPy. seed define a semente para reprodutibilidade
array_2D = rng.integers(low=0, high=50, size=12).reshape(6, 2) # Cria um array 2D 3x4 com números inteiros aleatórios entre 0 e 50
array_3D = rng.integers(low=0, high=7, size=(50)).reshape(2, 5, 5) # Cria um array 3D 2x2x5 com números inteiros aleatórios entre 0 e 7

# Função para encontrar os índices de elementos não nulos em um array 3D
def nonzero_indices_(array_3D):
    '''Encontra os índices de elementos não nulos em um array 3D'''
    indices_nonzero = np.nonzero(array_3D)
    print(f'\nindices_nonzero: {indices_nonzero}')
    print(f'Elementos não nulos: {array_3D[indices_nonzero]}')

# Função para encontrar os índices de elementos não nulos em um array 3D usando np.where
def where_(array_3D):
    '''Encontra os índices de elementos não nulos em um array 3D usando np.where'''
    indices_where = np.where(array_3D == 0, np.nan, array_3D * 2)
    print(f'\nindices_where: \n{indices_where}')

# Função para encontrar os índices de elementos não nulos em um array 3D usando np.argwhere
def argwhere_(array_3D):
    '''Encontra os índices de elementos não nulos em um array 3D usando np.argwhere'''
    indices_argwhere = np.argwhere(array_3D != 0)
    print(f'\nindices_argwhere: \n{indices_argwhere}')

# Bloco principal do programa
if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Função nonzero_indices', getdoc(nonzero_indices_))
    print(f'Função where_', getdoc(where_))
    print(f'Função argwhere_', getdoc(argwhere_))
    print(f'\nDados 2D: \n{array_2D}')
    plt.scatter(array_2D[:, 0], array_2D[:, 1])
    plt.show()
    print(f'\nDados 3D: \n{array_3D}')
    nonzero_indices_(array_3D)
    where_(array_3D)
    argwhere_(array_3D)