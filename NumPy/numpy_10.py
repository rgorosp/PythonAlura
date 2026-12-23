'''
Função que demonstra o uso de operações elemento a elemento entre arrays do NumPy.
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

# Cria um gerador de números aleatórios do NumPy com uma semente fixa para reprodutibilidade. seed garante que os números gerados sejam os mesmos em execuções diferentes.d
rng = np.random.default_rng(seed=42) # Cria um gerador de números aleatórios do NumPy. Seed=42 garante reprodutibilidade

array_0 = rng.integers(low=0, high=20, size=20).reshape(4, 5) # Cria um array 4x5 de números inteiros aleatórios entre 0 e 20
array_1 = rng.integers(low=0, high=20, size=20).reshape(4, 5) # Cria outro array 4x5 de números inteiros aleatórios entre 0 e 20

# Função que calcula o máximo elemento a elemento entre dois arrays
def maximum_(array_0, array_1):
    '''Calcula o máximo elemento a elemento entre dois arrays.'''
    resultado = np.maximum(array_0, array_1)
    print(f'\nResultado Função Maximum:\n{resultado}')

# Função que calcula o mínimo elemento a elemento entre dois arrays
def minimum_(array_0, array_1):
    '''Calcula o mínimo elemento a elemento entre dois arrays.'''
    resultado = np.minimum(array_0, array_1)
    print(f'\nResultado Função Minimum:\n{resultado}')

# Função que calcula o maior elemento a elemento entre dois arrays
def greater_(array_0, array_1):
    '''Calcula o maior elemento a elemento entre dois arrays.'''
    resultado = np.greater(array_0, array_1)
    print(f'\nResultado Função Greater:\n{resultado}')

# Função que calcula se os elementos de array_0 são menores ou iguais aos de array_1
def less_equal_(array_0, array_1):
    '''Calcula se os elementos de array_0 são menores ou iguais aos de array_1.'''
    resultado = np.less_equal(array_0, array_1)
    print(f'\nResultado Função Less Equal:\n{resultado}')

# Função que calcula se os elementos de array_0 são iguais aos de array_1
def equal_(array_0, array_1):
    '''Calcula se os elementos de array_0 são iguais aos de array_1.'''
    resultado = np.equal(array_0, array_1)
    print(f'\nResultado Função Equal:\n{resultado}')

# Função que calcula o "logical and" elemento a elemento entre dois arrays
# Retorna True se ambos os elementos forem True, caso contrário False
# Para considerar False, o elemento deve ser zero
def logical_and_(array_0, array_1):
    '''Calcula o "logical and" elemento a elemento entre dois arrays.'''
    resultado = np.logical_and(array_0, array_1)
    print(f'\nResultado Função Logical And:\n{resultado}')

# Bloco principal do programa
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')

    print("*" * 12)
    print("DOCUMENTAÇÃO")
    print("*" * 12)
    print(f'Função maximum_....: {getdoc(maximum_)}')
    print(f'Função minimum_....: {getdoc(minimum_)}')
    print(f'Função greater_....: {getdoc(greater_)}')
    print(f'Função less_equal_.: {getdoc(less_equal_)}')
    print(f'Função equal_......: {getdoc(equal_)}')
    print(f'Função logical_and_: {getdoc(logical_and_)}')
    input('\nPressione Enter para continuar...\n')
    
    print(f'Array 0:\n{array_0}')
    print(f'Array 1:\n{array_1}')
    maximum_(array_0, array_1)
    minimum_(array_0, array_1)
    greater_(array_0, array_1)
    less_equal_(array_0, array_1)
    equal_(array_0, array_1)
    logical_and_(array_0, array_1)
