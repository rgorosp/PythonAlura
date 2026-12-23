'''
Função principal para análise de dados do dataset census.csv. Utilizamos
os atributos do dataset para realizar análises, como a coluna "age".
'''
import os # importa o módulo os para interações com o sistema operacional
import pandas as pd # importa o módulo pandas para manipulação de dados em estruturas DataFrame e Series
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python

dataset = pd.read_csv('c:\\arquivos\\census.csv')

dados_age = np.array(dataset["age"])

# Converte a coluna "age" do dataset em um array numpy
if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Dados do dataset: \n{dataset}')
    print(f'Coluna Age: \n{dataset["age"]}')
    print(f'Array Age: \n{dados_age}')

    # Exibe os primeiros e últimos registros do dataset usando head, tail
    print(f'Primeiros 5 Registros do dataset: \n{dataset.head()}')
    print(f'Últimos 5 Registros do dataset: \n{dataset.tail()}')

    # Exibe os primeiros e últimos registros do dataset usando iloc
    print(f'Primeiros 5 Registros usando iloc: \n{dataset.iloc[:5]}')
    print(f'Últimos 5 Registros usando iloc: \n{dataset.iloc[-5:]}')
    print(f'Registros do índice 5 ao 10 usando iloc: \n{dataset.iloc[5:11]}')

    # Exibe o índice e a idade usando reset_index() para reiniciar o índice do DataFrame
    print(f'Índice e idade: \n{dataset[["age"]].reset_index()}')
    print(f'Quantidade de Registros: \n{len(dataset)}')

    contador = 0
    lista = []
    for i in dataset["age"].items():
        print(i)
        if i[1] > 50:
            contador += 1 
            lista.append(i[1])
    print(f'Quantidade de pessoas com idade maior que 50: {contador}')
    print(f'Lista de idades maiores que 50: {lista}')
            

