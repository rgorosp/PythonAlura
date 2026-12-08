'''
Programa para demonstrar operações com matrizes 2D usando NumPy.
'''
import os, numpy as np
from inspect import getdoc

def array_2D():
    ''' Funcao(array_2D): Cria uma matriz 2D de 4x3 com valores de 1 a 12.'''
    array_2D = np.arange(1, 13).reshape(4, 3)
    return array_2D

def funcao_var(matriz):
    ''' Funcao(funcao_var): Recebe uma matriz 2D e imprime suas dimensoes e soma dos elementos.'''
    print(f'\nVariancia por coluna: {matriz.var(axis=0)}')
    print(f'\nVariancia por linha: {matriz.var(axis=1)}')
    print(f'\nVariancia total: {matriz.var()}')

def funcao_std(matriz):
    ''' Funcao(funcao_std): Recebe uma matriz 2D e imprime o desvio padrão por coluna, linha e total.'''
    print(f'\nDesvio padrão por coluna: {matriz.std(axis=0)}')
    print(f'\nDesvio padrão por linha: {matriz.std(axis=1)}')
    print(f'\nDesvio padrão total: {matriz.std()}')

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(getdoc(array_2D))
    print(getdoc(funcao_var))
    print(getdoc(funcao_std))
    input(("\nPressione Enter para continuar..."))
    matriz = array_2D()
    print(f'\nMatriz 2D": \n{matriz}')
    funcao_var(matriz)
    funcao_std(matriz)



