'''
Funções e exemplos de uso do pandas com Series e arrays numpy utilizando arrays numpy aleatórios e demonstrando operações de fatiamento em séries pandas
'''
import os # importa o módulo os para interações com o sistema operacional
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
import pandas as pd # importa o módulo pandas para manipulação de dados em estruturas DataFrame e Series
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python

serie_dados = pd.Series([10, 20, 30, 40, 50]) # cria uma série pandas com os dados fornecidos
array_dados = np.array([10, 20, 30, 40, 50]) # cria um array numpy com os dados fornecidos
indices = ['a', 'b', 'c', 'd', 'e'] # define os índices para a série pandas
array_dados1 = np.random.randint(low=0, high=100, size=10) # cria um array numpy com 10 números aleatórios entre 0 e 100
indice_dados1 = np.arange(0, 10)
dicionario_dados = {'a': 10, 'b': 20, 'c': 30, 'd': 40, 'e': 50} # cria um dicionário com os dados fornecidos

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Versão do pandas: {pd.__version__}')

    print(f'Dados da série: \n{serie_dados}') # exibe os dados da série pandas
    print(f'Dados do array: \n{pd.Series(array_dados, index=indices)}') # exibe os dados do array numpy
    
    print(f'Valor do Shape da série: {serie_dados.shape}') # exibe o shape da série pandas')
    
    print(f'Valor da Dimensão: {serie_dados.ndim}') # exibe a dimensão da série pandas
    
    print(f'Valor do Tamanho: {serie_dados.size}') # exibe o tamanho da série pandas
    print(f'Índices da série: {serie_dados.index}') # exibe os índices da série pandas
    
    print(f'Dados do array 1: \n{pd.Series(array_dados1, index=indice_dados1)}') # exibe os dados do array numpy com índices definidos
    
    print(f'Dados do dicionário: \n{pd.Series(dicionario_dados)}') # exibe os dados do dicionário como uma série pandas
