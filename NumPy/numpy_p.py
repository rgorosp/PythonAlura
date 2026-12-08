'''
Calcula e imprime os maiores e menores elementos de uma matriz 2D, bem como seus índices.
'''
import os, numpy as np
def funcao_max(array):
    # Calcula e imprime os maiores elementos por coluna e por linha, e o
    # axis=0 indica colunas 
    print(f'\nMaiores elementos por coluna: {np.max(array, axis=0)}')
    # axis=1 indica linhas 
    print(f'Maiores elementos por linha: {np.max(array, axis=1)}')
    # Calcula os maiores elementos por linha como matriz 1D 
    matriz_1D = array.max(axis=1, keepdims=True)
    print(f'Maiores elementos por linha (como matriz 1D): \n{matriz_1D}')

def funcao_argmax(array):
    # Calcula e imprime os índices dos maiores elementos por coluna e por linha
    print(f'\nÍndices dos maiores elementos por coluna: {np.argmax(array, axis=0)}')
    print(f'Índices dos maiores elementos por linha: {np.argmax(array, axis=1)}')

def funcao_min(array):
    # Calcula e imprime os menores elementos por coluna e por linha
    print(f'\nMenores elementos por coluna: {np.min(array, axis=0)}')
    print(f'Menores elementos por linha: {np.min(array, axis=1)}')

def funcao_argmin(array):
    # Calcula e imprime os índices dos menores elementos por coluna e por linha
    print(f'\nÍndices dos menores elementos por coluna: {np.argmin(array, axis=0)}')
    print(f'Índices dos menores elementos por linha: {np.argmin(array, axis=1)}')

def matriz_2D():
    array_2D = np.array([[4, 2, 12],
                        [10, 5, 6],
                        [1, 11, 9],
                        [7, 8, 3]])
    return array_2D
    
if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'matriz_2D: \n{matriz_2D()}')
    print(f'matriz_2D shape: {matriz_2D().shape}')
    funcao_max(matriz_2D())
    funcao_argmax(matriz_2D())
    funcao_min(matriz_2D())
    funcao_argmin(matriz_2D())

