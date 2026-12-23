'''
Função para demonstrar operações estatísticas com NumPy, incluindo percentil, quantil, mediana, média e média ponderada
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=42) # Cria um gerador de números aleatórios usando a nova API do numpy

vetor1 = rng.integers(low=-10, high=10, size=4) # Gera um vetor de 4 números inteiros aleatórios entre -10 e 10

matriz1 = rng.integers(low=-10, high=10, size=12).reshape(4, 3) # Gera uma matriz 4x3 de números inteiros aleatórios entre -10 e 10

# Função para calcular o percentil de um conjunto de dados
def percentil_(dados, perc):
    '''Calcula e imprime o percentil especificado de um conjunto de dados'''
    result = np.percentile(dados, perc)
    return result

# Função para calcular o quantil de um conjunto de dados
def quantile_(dados, q):
    '''Calcula e imprime o quantil especificado de um conjunto de dados'''
    result = np.quantile(dados, q)
    return result

# Função para calcular a mediana de um conjunto de dados
def median_(dados, x):
    '''Calcula e imprime a mediana de um conjunto de dados'''
    result = np.median(dados, axis=x)
    return result

# Função para calcular a média de um conjunto de dados
def mean_(dados, x=None):
    '''Calcula e imprime a média de um conjunto de dados'''
    result = np.mean(dados, axis=x)
    return result

# Função para calcular a média ponderada de um conjunto de dados
def average_(dados, *pesos, axis=None):
    '''Calcula e imprime a média ponderada de um conjunto de dados'''
    result = np.average(dados, weights=pesos, axis=axis)
    return result

# Bloco principal do programa, executado apenas quando o script é executado diretamente
if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear") # Limpa a tela do terminal, compatível com Windows e Unix

    # Exibe a documentação das funções percentil_ e quantile_
    print("DOCUMENTAÇÃO:")
    print(f'Função percentil_: {getdoc(percentil_)}')
    print(f'Função quantile_.: {getdoc(quantile_)}')
    print(f'Função median_...: {getdoc(median_)}')
    print(f'Função mean_.....: {getdoc(mean_)}')
    print(f'Função average_..: {getdoc(average_)}')
    
    input("\nPressione Enter para continuar...\n")

    # Exibe os dados do vetor e da matriz
    print(f'Dados Vetor: {vetor1}')
    print(f'Dados Matriz: \n{matriz1}')

    # Calcula e exibe os percentis do vetor e da matriz
    resultado = percentil_(vetor1, 50)
    print(f'\nPercentil 50 do vetor: {resultado}')
    resultado1 = percentil_(vetor1, 90)
    print(f'Percentil 90 do vetor: {resultado1}')
    resultado2 = percentil_(matriz1, 15).round(2)
    print(f'Percentil 15 da matriz: {resultado2}')

    # Calcula e exibe os quantis do vetor e da matriz
    resultado3 = quantile_(vetor1, 0.5)
    print(f'\nQuantil 0.5 do vetor: {resultado3}')
    resultado4 = quantile_(vetor1, 0.9)
    print(f'Quantil 0.9 do vetor: {resultado4}')
    resultado5 = quantile_(matriz1, 0.15).round(2)
    print(f'Quantil 0.15 da matriz: {resultado5}')

    # Calcula e exibe a mediana da matriz
    resultado6 = median_(vetor1, None)
    print(f'\nMediana do vetor: {resultado6}')
    resultado7 = median_(matriz1, None)
    print(f'Mediana da matriz: {resultado7}')
    resultado8 = median_(matriz1, 1)
    print(f'Mediana da matriz ao longo do eixo 1: {resultado8}')

    # Calcula e exibe a média do vetor e da matriz
    resultado9 = mean_(vetor1)
    print(f'\nMédia do vetor: {resultado9}')
    resultado10 = mean_(matriz1, None)
    print(f'Média da matriz: {resultado10}')
    resultado11 = mean_(matriz1, 1)
    print(f'Média da matriz ao longo do eixo 1: {resultado11}')

    # Calcula e exibe a média ponderada do vetor com os pesos fornecidos
    resultado12 = average_(vetor1, 0.15, 0.25, 0.4, 0.2).round(2)
    print(f'Média ponderada do vetor: {resultado12}')
    resultado13 = average_(matriz1, 0.1, 0.2, 0.3, axis=1)
    print(f'Média ponderada da matriz: {resultado13}')

