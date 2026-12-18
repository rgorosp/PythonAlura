'''
Programa utilizando NumPy para operações com arrays e manipulação de dados numéricos
'''
import os # Usado para manipulação de arquivos e diretórios
import numpy as np # Usado para operações numéricas e manipulação de arrays
import matplotlib.pyplot as plt # Usado para criação de gráficos
from inspect import getdoc # Usado para obter a documentação de funções
from inspect import signature # Usado para obter a assinatura de funções

rng1 = np.random.default_rng(seed=10)

array_0 = rng1.integers(low=-10, high = 10, size=20).reshape(4,5) # Cria um array 4x5 com números aleatórios entre -10 e 10

array_1 = rng1.integers(low=-10, high = 10, size=20).reshape(4,5) # Cria outro array 4x5 com números aleatórios entre -10 e 10

# Função para imprimir uma linha de separação
def asterisco():
    '''Imprime uma linha de separação'''
    print(f'*' * 80)

# Função para imprimir uma linha de separação com traços
def tracejado():
    '''Imprime uma linha de separação com traços'''
    print(f'-' * 80)

# Função para somar dois arrays e imprimir o resultado
def add_(array_0, array_1):
    '''Soma dois arrays e imprime o resultado'''
    result = np.add(array_0, array_1)
    print(f'\nResultado da adição: \n{result}')

# Função para subtrair dois arrays e imprimir o resultado
def subtract_(array_0, array_1):
    '''Subtrai dois arrays e imprime o resultado'''
    result = np.subtract(array_0, array_1)
    print(f'\nResultado da subtração: \n{result}')

# Função para multiplicar dois arrays e imprimir o resultado
def multiply_(array_0, array_1):
    '''Multiplica dois arrays e imprime o resultado'''
    result = np.multiply(array_0, array_1)
    print(f'\nResultado da multiplicação: \n{result}')

# Função para dividir dois arrays e imprimir o resultado
def divide_(array_0, array_1):
    '''Divide dois arrays e imprime o resultado'''
    result = np.divide(array_0, array_1)
    print(f'\nResultado da divisão: \n{result}')

# Função para calcular o módulo de dois arrays e imprimir o resultado
def mod_(array_0, divisor):
    '''Calcula o módulo de dois arrays e imprime o resultado'''
    result = np.mod(array_0, divisor)
    print(f'\nResultado do módulo: \n{result}')

# Função para calcular o quociente e o resto da divisão de dois arrays e imprimir o resultado
def divmod_(array_0, divisor):
    '''Calcula o quociente e o resto da divisão de dois arrays e imprime o resultado'''
    result = np.divmod(array_0, divisor)
    print(f'\nResultado do divmod: \n{result}')

# Função para calcular o valor absoluto de um array e imprimir o resultado
def absolute_(array_0):
    '''Calcula o valor absoluto de um array e imprime o resultado'''
    result = np.absolute(array_0)
    print(f'\nResultado do valor absoluto: \n{result}')

def diff_(array_0, n):
    '''Calcula a diferença entre elementos consecutivos de um array e imprime o resultado'''
    result = np.diff(array_0, n)
    print(f'\nResultado da diferença: \n{result}')
    return result

# Ponto de entrada do script
if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear") 
    print("Script iniciado.")
    asterisco()
    print("Informações das Funções usados no Programa")
    asterisco()
    
    print(f'Função add_: ', getdoc(add_))
    print(f'Signature add_: {signature(add_)}')
    tracejado()
    
    print(f'Função subtract_: ', getdoc(subtract_))
    print(f'Signature subtract_: {signature(subtract_)}')
    tracejado()

    print(f'Função multiply_: ', getdoc(multiply_))
    print(f'Signature multiply_: {signature(multiply_)}')
    tracejado()
    
    print(f'Função divide_: ', getdoc(divide_))
    print(f'Signature divide_: {signature(divide_)}')
    tracejado()

    print(f'Função mod_: ', getdoc(mod_))
    print(f'Signature mod_: {signature(mod_)}')
    tracejado()

    print(f'Função divmod_: ', getdoc(divmod_))
    print(f'Signature divmod_: {signature(divmod_)}')
    tracejado()

    print(f'Função absolute_: ', getdoc(absolute_))
    print(f'Signature absolute_: {signature(absolute_)}')
    tracejado()

    print(f'Função diff_: ', getdoc(diff_))
    print(f'Signature diff_: {signature(diff_)}')
    asterisco()

    print(f'\narray_0: \n{array_0}')
    print(f'array_1: \n{array_1}')
    add_(array_0, array_1)
    subtract_(array_0, array_1)
    multiply_(array_0, array_1)
    divide_(array_0, array_1)
    mod_(array_0, 2)
    divmod_(array_0, 2)
    absolute_(array_0)
    resultado_diff = diff_(array_0, 1)

    # Gráfico: array original x resultado do np.diff (mapa de calor com os valores em cada célula)
    fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(12, 5))

    for ax, dados, titulo in [(ax0, array_0, 'array_0 (original)'),
                              (ax1, resultado_diff, 'np.diff(array_0, n=1)')]:
        img = ax.imshow(dados, cmap='viridis', interpolation='none')
        ax.set_title(titulo)
        ax.set_xlabel('Coluna')
        ax.set_ylabel('Linha')
        fig.colorbar(img, ax=ax)
        for (lin, col), valor in np.ndenumerate(dados): # Escreve o valor em cada célula
            ax.text(col, lin, valor, ha='center', va='center', color='white')

    plt.tight_layout()
    plt.show()








