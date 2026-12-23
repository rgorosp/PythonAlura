'''
Função para demonstrar concatenação de séries e criação de gráfico de barras
utilizando pandas, numpy e matplotlib
'''
import os # importa o módulo os para interações com o sistema operacional
import pandas as pd # importa o módulo pandas para manipulação de dados em estruturas DataFrame e Series
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
import matplotlib # importa o pacote matplotlib (usado para obter a versão)
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
import sys # importa o módulo sys para obter informações do interpretador Python
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python

rng = np.random.default_rng(seed=42) # cria um gerador de números aleatórios do numpy
array_dados = rng.integers(low=0, high=100, size=10) # cria um array numpy com 10 números aleatórios entre 0 e 100
serie_dados = pd.Series(array_dados) # cria uma série pandas a partir do array numpy
serie_dados_copia = serie_dados.copy() # cria uma cópia da série pandas
serie_dados_1 = {'10': 101, '11': 102}
serie_dados_1 = pd.Series(serie_dados_1) # cria uma série pandas a partir do dicionário

# Função para criar um histograma a partir da série concatenada 'grafico'
def histograma():
    '''Cria um gráfico de barras a partir da série concatenada "grafico"'''
    fig, ax = plt.subplots(figsize=(9, 4.5), layout='constrained')
    posicoes = np.arange(len(grafico))
    barras = ax.bar(posicoes, grafico.values, color="#126E04", width=0.7)
    ax.set(title='Valores da série concatenada', xlabel='Índice', ylabel='Valor')
    ax.set_xticks(posicoes, labels=grafico.index.astype(str))
    ax.bar_label(barras, padding=3)
    ax.margins(y=0.15)
    ax.yaxis.get_major_locator().set_params(integer=True, nbins=6)
    ax.set_axisbelow(True)
    ax.grid(axis='y', alpha=0.25)
    plt.show()

# Ponto de entrada do script Python
if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Versão do pandas....: {pd.__version__}')
    print(f'Versão do numpy.....: {np.__version__}')
    print(f'Versão do matplotlib: {matplotlib.__version__}')
    print(f'Versão do Python....: {sys.version}')

    print(f'\nDOCUMENTAÇÃO:')
    print(f'Função histograma: {getdoc(histograma)}')
    input('Pressione Enter para continuar...')

    print(f'\nDados do array: \n{array_dados}') # exibe os dados do array numpy
    print(f'Dados da série: \n{serie_dados}') # exibe os dados da série pandas
    print(f'Dados da cópia da série: \n{serie_dados_copia}') # exibe os dados da cópia da série pandas
    grafico = pd.concat([serie_dados_copia, serie_dados_1])
    print(f'Dados concatenados: \n{grafico}')
    histograma()
