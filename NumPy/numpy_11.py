'''
Funções para cálculo de produto escalar e produto escalar conjugado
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

# Funções para cálculo de produto escalar e produto escalar conjugado
def dot_(a, b):
    '''Calcula o produto escalar entre os vetores ou matrizes a e b.'''
    result = np.dot(a, b) # Calcula o produto escalar entre os vetores a e b
    return result

# Função para cálculo de produto escalar conjugado
def vdot_(a, b):
    '''Calcula o produto escalar conjugado entre os vetores a e b.'''
    result = np.vdot(a, b) # Calcula o produto escalar conjugado entre os vetores a e b
    return result

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    print("DOCUMENTAÇÃO")
    print(f'Função dot_: {getdoc(dot_)}')
    print(f'Função vdot_: {getdoc(vdot_)}')
    input("\nPressione Enter para continuar...\n")
    print("Vetor 1:", vetor_1) # Exibe o vetor 1
    print("Vetor 2:", vetor_2) # Exibe o vetor 2
    print("Matriz 1:\n", matriz_1) # Exibe a matriz 1
    print("Matriz 2:\n", matriz_2) # Exibe a matriz 2
    print("Matriz 3:\n", matriz_3) # Exibe a matriz 3
    print("Matriz 4:\n", matriz_4) # Exibe a matriz 4
    
    dot_(vetor_1, vetor_2) # Calcula o produto escalar entre vetor_1 e vetor_2
    result = dot_(vetor_1, vetor_2) # Calcula o produto escalar entre vetor_1 e vetor_2
    print(f"Produto escalar (vetor): {result}") # Exibe o resultado do produto escalar
    result1 = dot_(matriz_1, matriz_2) # Calcula o produto escalar entre matriz_1 e matriz_2
    print(f"Produto escalar (matriz): \n{result1}") # Exibe o resultado do produto escalar entre matrizes
    result2 = dot_(matriz_2, vetor_1) # Calcula o produto escalar entre matriz_2 e vetor_1)
    print(f"Produto escalar (matriz x vetor): \n{result2}") # Exibe o resultado do produto escalar entre matriz_2 e vetor_1
    
    result3 = vdot_(vetor_1, vetor_2) # Calcula o produto escalar conjugado entre vetor_1 e vetor_2
    print(f"Produto escalar conjugado (vetor): {result3}") # Exibe o resultado do produto escalar conjugado entre vetor_1 e vetor_2