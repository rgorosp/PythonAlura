'''
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=42) # Cria um gerador de números aleatórios usando a nova API do numpy

vetor1 = rng.integers(low=-10, high=10, size=4) # Gera um vetor de 4 números inteiros aleatórios entre -10 e 10
matriz1 = rng.integers(low=-10, high=10, size=12).reshape(4, 3) # Gera uma matriz 4x3 de números inteiros aleatórios entre -10 e 10

# Função para calcular o desvio padrão de um array numpy, com suporte a eixo opcional
def std_(array, axis=None):
    """Calcula o desvio padrão de um array numpy."""
    return np.std(array, axis=axis)

# Função para calcular a variância de um array numpy, com suporte a eixo opcional
def var_(array, axis=None):
    """Calcula a variância de um array numpy."""
    return np.var(array, axis=axis)

# Função para calcular a covariância entre dois arrays numpy, com suporte a rowvar opcional
def cov_(array1, array2, rowvar=False):
    """Calcula a covariância entre dois arrays numpy."""
    return np.cov(array1, array2, rowvar=rowvar)

# Função para calcular o coeficiente de correlação entre dois arrays numpy, com suporte a rowvar opcional
def corrcoef_(array1, array2, rowvar=False):
    """Calcula o coeficiente de correlação entre dois arrays numpy."""
    return np.corrcoef(array1, array2, rowvar=rowvar)

# Bloco principal do programa
if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear")
    # Limpa a tela antes de exibir a documentação e os resultados
    print("DOCUMENTAÇÃO:")
    print(f'Função std_.....: {getdoc(std_)}')
    print(f'Função var_.....: {getdoc(var_)}')
    print(f'Função cov_.....: {getdoc(cov_)}')
    print(f'Função corrcoef_: {getdoc(corrcoef_)}')
    input("\nPressione Enter para continuar...\n")

    # Exibe os dados do vetor1 e da matriz1
    print(f'Dados do vetor1: {vetor1}')
    print(f'Dados da matriz1: \n{matriz1}')

    # Calcula o desvio padrão do vetor1 e da matriz1 ao longo do eixo 1
    resultado = std_(vetor1)
    print(f'\nDesvio padrão do vetor1: {resultado}')
    resultado1 = std_(matriz1, 1)
    print(f'Desvio padrão da matriz1 ao longo do eixo 1: {resultado1}')

#     # Calcula a variância do vetor1 e da matriz1 ao longo do eixo 1
    resultado2 = var_(vetor1)
    print(f'\nVariância do vetor1: {resultado2}')
    resultado3 = var_(matriz1, 1)
    print(f'Variância da matriz1 ao longo do eixo 1: {resultado3}')

    # Calcula a covariância entre o vetor1 e a matriz1 ao longo das colunas (rowvar=False)
    resultado4 = cov_(vetor1, matriz1, rowvar=False)
    print(f'\nCovariância entre vetor1 e matriz1: \n{resultado4}')

    # Calcula o coeficiente de correlação entre o vetor1 e a matriz1 ao longo das colunas (rowvar=False)
    resultado5 = corrcoef_(vetor1, matriz1, rowvar=False)
    print(f'\nCoeficiente de correlação entre vetor1 e matriz1: \n{resultado5}')