'''
Função que demonstra operações com raízes quadradas e cúbicas em arrays NumPy, incluindo a plotagem das raízes cúbicas.
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=42) 

array_0 = rng.integers(low=-10, high=10, size=20).reshape(4, 5)

# Função que aplica a raiz quadrada ao array, inclusive valores negativos.
def sqrt_(array):
    '''Aplica a raiz quadrada e retorna valores complexos para entradas negativas.'''
    resultado = np.emath.sqrt(array)
    print(f'\nFunção sqrt_ aplicada:\n{resultado}')

# Função que aplica a raiz cúbica ao array
def cbrt_(array):
    '''Aplica a função cbrt do numpy ao array fornecido.'''
    resultado = np.cbrt(array)
    print(f'\nFunção cbrt_ aplicada:\n{resultado}')
    return resultado

# Função que plota as raízes cúbicas de uma matriz
def plotar_raizes_cubicas(resultado):
    """Exibe as raízes cúbicas na posição original de cada elemento."""
    linhas, colunas = resultado.shape
    limite = np.max(np.abs(resultado)) or 1
    fig, ax = plt.subplots(figsize=(8, 5), layout='constrained')
    fig.set_facecolor('#f8fafc')
    mapa = ax.imshow(resultado, cmap='RdBu', vmin=-limite, vmax=limite)
    ax.set_title('Raízes cúbicas da matriz', loc='left', pad=16,
                 fontsize=17, weight='bold', color='#17243b')
    ax.set_xticks(range(colunas))
    ax.set_yticks(range(linhas))
    ax.set(xlabel='Coluna', ylabel='Linha')
    ax.tick_params(length=0, pad=7, colors='#475569')
    ax.spines[:].set_visible(False)

    for (i, j), valor in np.ndenumerate(resultado):
        cor = 'white' if abs(valor) > 0.55 * limite else '#17243b'
        ax.text(j, i, f'{valor:.2f}'.replace('.', ','), ha='center',
                va='center', color=cor, fontsize=13, weight='bold')

    barra = fig.colorbar(mapa, ax=ax, shrink=0.85, pad=0.04)
    barra.outline.set_visible(False)
    plt.show()

# Bloco principal do programa
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear') 
    print(f'Função Sqrt: ', getdoc(sqrt_))
    print(f'Função Cbrt: ', getdoc(cbrt_))
    print(f'Função Plotar Raízes Cúbicas: ', getdoc(plotar_raizes_cubicas))
    input('\nPressione Enter para continuar...')
    print(f'\nArray 0:\n{array_0}')
    sqrt_(array_0)
    resultado = cbrt_(array_0)
    plotar_raizes_cubicas(resultado)
