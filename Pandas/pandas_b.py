'''
Funções e exemplos de uso do pandas com Series e arrays numpy
utilizando arrays numpy aleatórios e demonstrando operações de fatiamento em séries pandas
'''
import os # importa o módulo os para interações com o sistema operacional
import pandas as pd # importa o módulo pandas para manipulação de dados em estruturas DataFrame e Series
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python

dados = np.random.default_rng().random(size=10) # cria um array numpy com 10 números aleatórios entre 0 e 1
dados_series = pd.Series(dados) # cria uma série pandas a partir do array numpy de dados aleatórios

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Dados do array numpy: \n{dados}')
    print(f'Dados da série: \n{dados_series}') # exibe os dados da série pandas
    print(f'Fatiamento da série: \n{dados_series[:3]}') # exibe os primeiros 3 elementos da série pandas
    print(f'Fatiamento da série (últimos 3 elementos): \n{dados_series[5:]}') # exibe os últimos 3 elementos da série pandas
    print(f'Fatiamento da série (elementos do meio): \n{dados_series[2:7:2]}') # exibe os elementos do meio da série pandas