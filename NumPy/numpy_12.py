'''
Funções de álgebra linear com NumPy e visualização de matrizes
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=2) # Cria um gerador de números aleatórios do NumPy. Seed=2 garante reprodutibilidade

vetor_1 = rng.integers(low=-10, high=10, size=4) # Cria um vetor de 4 números inteiros aleatórios entre -10 e 10
vetor_2 = rng.integers(low=-10, high=10, size=4) # Cria um segundo vetor de 4 números inteiros aleatórios entre -10 e 10
matriz_1 = rng.integers(low=-10, high=10, size=(4, 3)) # Cria uma matriz 4x3 de números inteiros aleatórios entre -10 e 10
matriz_2 = rng.integers(low=-10, high=10, size=(3, 4)) # Cria uma segunda matriz 3x4 de números inteiros aleatórios entre -10 e 10
matriz_3 = rng.integers(low=-10, high=10, size=12).reshape(4, 3) # Cria uma terceira matriz 4x3 de números inteiros aleatórios entre -10 e 10
matriz_4 = rng.integers(low=-10, high=10, size=(3, 3)) # Cria uma quarta matriz 3x3 de números inteiros aleatórios entre -10 e 10

# Função para calcular o produto interno entre dois arrays (vetores ou matrizes)
def inner_(a, b):
    '''Calcula o produto interno entre dois arrays (vetores ou matrizes)'''
    result = np.inner(a, b) # Calcula o produto interno entre a e b
    return result

# Função para calcular o produto externo entre dois arrays (vetores ou matrizes)
def outer_(a, b):
    '''Calcula o produto externo entre dois arrays (vetores ou matrizes)'''
    result = np.outer(a, b) # Calcula o produto externo entre a e b
    return result

# Função para calcular a multiplicação entre dois arrays (vetores ou matrizes)
def matmul_(a, b):
    '''Calcula a multiplicação entre dois arrays (vetores ou matrizes)'''
    result = np.matmul(a, b) # Calcula a multiplicação entre a e b
    return result

# Função para calcular o determinante de uma matriz
def linalg_det_(a):
    '''Calcula o determinante de uma matriz'''
    result = np.linalg.det(a) # Calcula o determinante da matriz a
    return result

# Função para calcular a inversa de uma matriz
def linalg_inv_(a):
    '''Calcula a inversa de uma matriz'''
    result = np.linalg.inv(a) # Calcula a inversa da matriz a
    return result

# Função para visualizar uma matriz como heatmap usando matplotlib
def plot_matriz(matriz, titulo="Matriz"):
    '''Visualiza uma matriz como heatmap usando matplotlib'''
    plt.figure(figsize=(6, 4))
    plt.imshow(matriz, cmap='RdBu', aspect='auto')
    plt.colorbar(label='Valor')
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.xlabel('Coluna')
    plt.ylabel('Linha')
    plt.tight_layout()
    plt.show()

# Bloco principal do programa, executado apenas se o arquivo for executado diretamente
if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear") # Limpa a tela do terminal, compatível com Windows e Unix

    print("DOCUMENTAÇÃO:")
    print(getdoc(inner_)) # Exibe a documentação da função inner_
    print(getdoc(outer_)) # Exibe a documentação da função outer_
    print(getdoc(matmul_)) # Exibe a documentação da função matmul_
    print(getdoc(linalg_det_)) # Exibe a documentação da função linalg_det_
    print(getdoc(linalg_inv_)) # Exibe a documentação da função linalg_inv_
    input("\nPressione Enter para continuar...") # Pausa a execução até o usuário pressionar Enter

    print("Vetor 1:", vetor_1) # Exibe o vetor 1
    print("Vetor 2:", vetor_2) # Exibe o vetor 2
    print("Matriz 1:\n", matriz_1) # Exibe a matriz 1
    print("Matriz 2:\n", matriz_2) # Exibe a matriz 2
    print("Matriz 3:\n", matriz_3) # Exibe a matriz 3
    print("Matriz 4:\n", matriz_4) # Exibe a matriz 4

    print("Produto interno entre vetor_1 e vetor_2:", inner_(vetor_1, vetor_2)) # Calcula o produto interno entre vetor_1 e vetor_2
    print("Produto interno entre matriz_1 e matriz_3:\n", inner_(matriz_1, matriz_3)) # Calcula o produto interno entre matriz_1 e matriz_3

    print(f'Produto externo entre vetor_1 e vetor_2:\n', outer_(vetor_1, vetor_2)) # Calcula o produto externo entre vetor_1 e vetor_2
    print(f'Produto externo entre matriz_1 e matriz_3:\n', outer_(matriz_1, matriz_3)) # Calcula o produto externo entre matriz_1 e matriz_3

    print(f'\n multiplicação entre vetor_1 e vetor_2:\n', matmul_(vetor_1, vetor_2)) # Calcula a multiplicação entre vetor_1 e vetor_2
    print(f'\n multiplicação entre matriz_1 e matriz_2:\n', matmul_(matriz_1, matriz_2)) # Calcula a multiplicação entre matriz_1 e matriz_2

    print(f'\n Determinante da matriz_4:\n', linalg_det_(matriz_4)) # Calcula o determinante da matriz_4

    print(f'\n Inversa da matriz_4:\n', linalg_inv_(matriz_4)) # Calcula a inversa da matriz_4

    plot_matriz(matriz_4, titulo="Matriz 4") # Visualiza a matriz_4 como heatmap