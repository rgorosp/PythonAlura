'''
Aplica funções matemáticas a arrays usando NumPy.
Inclui funções para potência, exponencial, logaritmo e recíproco.
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=42) 

array_0 = rng.integers(low=-10, high=10, size=20).reshape(4, 5)
array_reciprocal = rng.integers(low=1, high=10, size=20).reshape(4, 5)

# Função que aplica a potência a um array usando numpy.power
def power_(array, exponent):
    '''Aplica a função power do numpy ao array fornecido com o expoente especificado.'''
    resultado = np.power(array, exponent)
    print(f'\nFunção power_ aplicada com expoente {exponent}:\n{resultado}')

# Função que aplica a exponencial a um array usando numpy.exp
def exp_(array, exponent):
    '''Aplica a função exp do numpy ao array fornecido com o expoente especificado.'''
    resultado = np.exp(array * exponent)
    print(f'\nFunção exp_ aplicada com expoente {exponent}:\n{resultado}')

# Função que aplica o logaritmo a um array usando numpy.log
# obs. nan ocorre quando o array contém valores não positivos, pois o logaritmo natural não é definido para esses valores.
def log_(array):
    '''Aplica a função log do numpy ao array fornecido.'''
    resultado = np.log(array)
    print(f'\nFunção log_ aplicada:\n{resultado}')

# Função que aplica o recíproco a um array usando numpy.reciprocal (alternativa a 1/array)
def reciprocal_(array):
    '''Aplica a função reciprocal do numpy ao array fornecido. Usa apenas valores > 0 para evitar divisão por zero.'''
    # Converte para float: com inteiros, np.reciprocal faz divisão inteira (1/5 -> 0)
    resultado = np.reciprocal(array.astype(float))
    print(f'\nArray para Reciprocal (valores > 0):\n{array}')
    print(f'\nFunção reciprocal_ aplicada:\n{resultado}')

# Função que plota a curva da potência e destaca os valores do array sobre ela
def plot_power(array, exponent):
    '''Plota a curva x^expoente em um intervalo contínuo e marca os valores do array sobre ela.'''
    x = np.linspace(array.min(), array.max(), 200)
    plt.plot(x, np.power(x, exponent), label=f'x^{exponent}')
    plt.scatter(array.ravel(), np.power(array, exponent).ravel(),
                color='red', zorder=3, label='valores do array')
    plt.title(f'np.power(array, {exponent})')
    plt.xlabel('x')
    plt.ylabel('resultado')
    plt.grid(alpha=0.3)
    plt.legend()
    plt.show()

# Função principal que será executada quando o script for chamado   
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear') 
    print(f'Função Power: ', getdoc(power_))
    print(f'Função Exp: ', getdoc(exp_))
    print(f'Função Log: ', getdoc(log_))
    print(f'Função Reciprocal: ', getdoc(reciprocal_))
    print(f'Função Plot Power: ', getdoc(plot_power))
    input('\nPressione Enter para continuar...')
    print(f'\nArray 0:\n{array_0}')
    power_(array_0, 2)
    exp_(array_0, 3)
    log_(array_0)
    reciprocal_(array_reciprocal)
    plot_power(array_0, 2)

