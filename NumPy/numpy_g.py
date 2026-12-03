'''
Exemplo de manipulação de arrays com NumPy.
Imprime elementos de arrays de diferentes dimensões.
'''
import os
import numpy as np
array_1d = np.array([1, 2, 3])
array_2d = np.array([[1, 2, 3], 
                     [4, 5, 6]])
array_3d = np.array([[[1, 2, 3], 
                      [4, 5, 6]], 
                      [[7, 8, 9], 
                       [10, 11, 12]]])

# Funções para imprimir elementos de arrays de diferentes dimensões
def primeira_dimensao(array):
    '''Imprime os elementos de um array de primeira dimensão'''
    print("Elementos do array de primeira dimensão:")
    for i in array_1d:
        print(i)

# Função para imprimir elementos de arrays 2D
def segunda_dimensao(array):
    '''Imprime os elementos de um array de segunda dimensão'''
    print("\nElementos do array de segunda dimensão:")
    for i in array_2d:
        print(i)

# Função para imprimir elementos de arrays 3D
def terceira_dimensao(array):
    '''Imprime os elementos de um array de terceira dimensão'''
    print("\nElementos do array de terceira dimensão:")
    for i in array:
        for j in i:
            print(j)

# Executa as funções de impressão de arrays de diferentes dimensões
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    help(primeira_dimensao)
    help(segunda_dimensao)
    help(terceira_dimensao)
    primeira_dimensao(array_1d)
    segunda_dimensao(array_2d)
    terceira_dimensao(array_3d)

