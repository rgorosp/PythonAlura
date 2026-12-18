'''
Programa de exemplos de funções do NumPy, incluindo nonzero, where, select e unravel_index
'''
import os
import numpy as np
import matplotlib.pyplot as plt
from inspect import getdoc

array_1D = np.arange(10)
array_2D = np.array([[1,0,0],
                    [0,2,0],
                    [3,4,0]])

# Função para encontrar os índices e elementos não nulos de um array 2D
def nonzero_():
    '''Encontra os índices e elementos não nulos de um array 2D'''
    indices_nonzero = np.nonzero(array_2D)
    print(f'\nindices_nonzero: {indices_nonzero}')
    print(f'Elementos não nulos: {array_2D[indices_nonzero]}')

# Função para encontrar os índices de elementos que satisfazem uma condição em um array 1D
def where_():
    '''Encontra os índices de elementos que satisfazem uma condição em um array 1D'''
    indices_where = np.where(array_1D > 5)
    print(f'\nindices_where: {indices_where}')
    indices_where_0 = np.where(array_1D < 5, array_1D, 1)
    print(f'indices_where_0: {indices_where_0}')
    indices_where_1 = np.where(array_1D % 2 == 0, array_1D, -1)
    print(f'indices_where_1: {indices_where_1}')

# Função para selecionar elementos de um array 1D com base em condições
def select_():
    '''Seleciona elementos de um array 1D com base em condições'''
    conditions = [array_1D < 3, array_1D > 7] # Resultado esperado: elementos < 3 serão multiplicados por 2, elementos > 7 serão multiplicados por 3
    choices = [array_1D * 2, array_1D * 3]
    result = np.select(conditions, choices, default=array_1D)
    print(f'\nselect_: {result}')

# Função para encontrar o índice não achatado de um elemento em um array 2D
def unravel_index_(index, shape):
    '''Encontra o índice não achatado de um elemento em um array 2D'''
    result = np.unravel_index(index, shape)
    print(f'\nFunção unravel_index: {tuple(int(i) for i in result)}')

# Função principal para executar os exemplos de NumPy
if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Função nonzero_: {getdoc(nonzero_)}')
    print(f'Função where_: {getdoc(where_)}')
    print(f'Função select_: {getdoc(select_)}')
    print(f'Função unravel_index_: {getdoc(unravel_index_)}')
    print(f'\nArray 1D: {array_1D}')
    print(f'Array 2D: \n{array_2D}')
    nonzero_()
    where_()
    select_()
    unravel_index_(8, array_2D.shape)