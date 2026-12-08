'''
Programa de demonstração das funções do NumPy para manipulação de matrizes.
Utilizando as funções do NumPy para criar, manipular e realizar operações em matrizes.
'''
import os, numpy as np
from inspect import getdoc

def matriz_2D():
    ''' Funcao(matriz_2D): Cria uma matriz 2D de 4x3 com valores de 1 a 12.'''
    array_2D = np.arange(1, 13).reshape(4, 3)
    return array_2D

def funcao_clip(array):
    ''' Funcao(funcao_clip): Limita os valores da matriz entre 4 e 10.'''
    print(f'\nMatriz original: \n{array}')
    matriz_clip = np.clip(array, 4, 10)
    print(f'Matriz após clip (valores entre 4 e 10): \n{matriz_clip}')

def funcao_linspace(start, stop, num):
    ''' Funcao(funcao_linspace): Cria um array 2D de 4x3 com valores igualmente espaçados entre start e stop.'''
    array_linspace = np.linspace(start, stop, num).reshape(4, 3).round(2)
    print(f'\nArray linspace ({start}, {stop}, {num}): \n{array_linspace}')

def funcao_sum(array):
    ''' Funcao(funcao_sum): Calcula a soma de todos os elementos da matriz.'''
    print(f'\nSoma de todos os elementos da matriz: {np.sum(array)}')
    print(f'\nSoma dos elementos da matriz por coluna: {np.sum(array, axis = 0)}')
    print(f'\nSoma dos elementos da matriz por linha: {np.sum(array, axis = 1)}')

def funcao_cumsum(array):
    ''' Funcao(funcao_cumsum): Calcula a soma cumulativa dos elementos da matriz.'''
    print(f'\nSoma cumulativa dos elementos da matriz: {np.cumsum(array)}')
    print(f'\nSoma cumulativa dos elementos da matriz por coluna: {np.cumsum(array, 
                                                                             axis = 0)}')
    print(f'\nSoma cumulativa dos elementos da matriz por linha: {np.cumsum(array, 
                                                                             axis = 1)}')
def funcao_mean(array):
    ''' Funcao(funcao_mean): Calcula a média dos elementos da matriz.'''
    print(f'\nMédia dos elementos da matriz: {np.mean(array)}')
    print(f'\nMédia dos elementos da matriz por coluna: {np.mean(array, axis = 0)}')
    print(f'\nMédia dos elementos da matriz por linha: {np.mean(array, axis = 1)}')

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(getdoc(matriz_2D))
    print(getdoc(funcao_clip))
    print(getdoc(funcao_linspace))
    print(getdoc(funcao_sum))
    print(getdoc(funcao_cumsum))
    print(getdoc(funcao_mean))
    input('\nPressione Enter para continuar...')
    print(f'matriz_2D: \n{matriz_2D()}')
    print(f'\nmatriz_2D shape: \n{matriz_2D().shape}')
    funcao_clip(matriz_2D())
    funcao_linspace(0, 1, 12)
    funcao_sum(matriz_2D())
    funcao_cumsum(matriz_2D())
    funcao_mean(matriz_2D())
