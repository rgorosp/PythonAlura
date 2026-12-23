'''
Função para plotar gráficos de dispersão do conjunto de dados Iris.
'''
import os # importa o módulo os para interações com o sistema operacional
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python
import sklearn # importa o módulo sklearn para aprendizado de máquina
from sklearn.datasets import load_iris # importa a função load_iris do módulo sklearn.datasets para carregar o conjunto de dados Iris

iris_data = load_iris() # carrega o conjunto de dados Iris e armazena na variável iris_data
iris_features = iris_data['data'] # extrai as características do conjunto de dados Iris e armazena na variável iris_features, os dados corresponde às colunas de comprimento e largura das sépalas e pétalas.
iris_especies = iris_data['target'] # códigos das espécies (0, 1, 2) de cada flor
iris_nomes_especies = iris_data['target_names'] # nomes das espécies: setosa, versicolor, virginica

def plotar_comprimento_largura(features, especies, nomes_especies, arquivo_saida=None):
    '''
    Plota a relação entre comprimento e largura das sépalas e das pétalas do Iris.

    Cria dois gráficos de dispersão lado a lado (sépala e pétala), com uma cor
    por espécie e um marcador destacando a mediana de cada espécie.

    Parâmetros:
        features (np.ndarray): matriz (n, 4) -> [comp. sépala, larg. sépala, comp. pétala, larg. pétala]
        especies (np.ndarray): vetor (n,) com o código da espécie de cada flor
        nomes_especies (list): nomes das espécies, na ordem dos códigos
        arquivo_saida (str | None): caminho para salvar a imagem PNG (opcional)
    '''
    # Paleta discreta e acessível (uma cor por espécie)
    cores = ['#2E86AB', '#E07A5F', '#3D9970']

    # Pares (coluna comprimento, coluna largura, título) para cada subgráfico
    paineis = [
        (0, 1, 'Sépala'),
        (2, 3, 'Pétala'),
    ]

    fig, eixos = plt.subplots(1, 2, figsize=(13, 5.5), facecolor='white')
    fig.suptitle('Iris — Comprimento × Largura', fontsize=17, fontweight='bold',
                 color='#222222', x=0.06, ha='left', y=0.98)
    fig.text(0.06, 0.895, 'Cada ponto é uma flor; o losango marca a mediana da espécie',
             fontsize=10.5, color='#666666', ha='left')

    for eixo, (col_comp, col_larg, titulo) in zip(eixos, paineis):
        for codigo, nome in enumerate(nomes_especies):
            filtro = especies == codigo
            comprimento = features[filtro, col_comp]
            largura = features[filtro, col_larg]

            # Pontos individuais
            eixo.scatter(comprimento, largura, s=46, color=cores[codigo], alpha=0.7,
                         edgecolor='white', linewidth=0.7, label=nome.capitalize(), zorder=3)

            # Mediana da espécie (calculada com NumPy)
            eixo.scatter(np.median(comprimento), np.median(largura), s=140, marker='D',
                         color=cores[codigo], edgecolor='#222222', linewidth=1.2, zorder=4)

        # Estilo limpo: sem bordas superior/direita, grade suave
        eixo.set_title(titulo, fontsize=13, fontweight='semibold', color='#333333', loc='left', pad=10)
        eixo.set_xlabel('Comprimento (cm)', fontsize=10.5, color='#444444')
        eixo.set_ylabel('Largura (cm)', fontsize=10.5, color='#444444')
        eixo.grid(True, color='#E5E5E5', linewidth=0.8, zorder=0)
        eixo.set_axisbelow(True)
        for lado in ('top', 'right'):
            eixo.spines[lado].set_visible(False)
        for lado in ('left', 'bottom'):
            eixo.spines[lado].set_color('#BBBBBB')
        eixo.tick_params(colors='#555555', labelsize=9.5)

    # Legenda única, compartilhada pelos dois gráficos
    handles, labels = eixos[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc='upper right', ncol=3, frameon=False,
               fontsize=10.5, bbox_to_anchor=(0.97, 0.93), markerscale=1.3)

    fig.tight_layout(rect=(0, 0, 1, 0.92))

    if arquivo_saida:
        fig.savefig(arquivo_saida, dpi=150, bbox_inches='tight')
        print(f'\nGráfico salvo em: {arquivo_saida}')

    plt.show()

# Ponto de entrada do script Python
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear') # limpa o terminal dependendo do sistema operacional

    # Imprime informações sobre o conjunto de dados Iris
    print(f'Dados do conjunto de dados Iris: \n{iris_features}')
    print(f'Características do Shape: {iris_features.shape}')

    # Calcula e imprime os percentis das características do conjunto de dados Iris
    resultado = np.percentile(iris_features, 10, axis=0)
    print(f'\nPercentil 10 das características: {resultado}')
    resultado = np.percentile(iris_features, 25, axis=0)
    print(f'Percentil 25 das características: {resultado}')
    resultado = np.percentile(iris_features, 50, axis=0)
    print(f'Percentil 50 das características: {resultado}')

    # Calcula e imprime os quantis das características do conjunto de dados Iris
    resultado = np.quantile(iris_features, 0.10, axis=0)
    print(f'\nQuantil 0.1 das características: {resultado}')
    resultado = np.quantile(iris_features, 0.25, axis=0)
    print(f'Quantil 0.25 das características: {resultado}')
    resultado = np.quantile(iris_features, 0.5, axis=0)
    print(f'Quantil 0.5 das características: {resultado}')

    # Chamada da função que gera o gráfico de comprimento × largura
    caminho_imagem = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grafico_iris_comprimento_largura.png')
    plotar_comprimento_largura(iris_features, iris_especies, iris_nomes_especies, caminho_imagem)

    
