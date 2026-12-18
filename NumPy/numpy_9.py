'''
Função que demonstra o uso de funções trigonométricas e hiperbólicas do NumPy.
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

# Função que converte um ângulo de graus para radianos
def radians_(angle):
    '''Converte um ângulo de graus para radianos.'''
    resultado = np.radians(angle)
    return resultado

# Função que calcula o seno de um ângulo em radianos
def sin_(angle):
    '''Calcula o seno de um ângulo em radianos.'''
    resultado = np.sin(angle)
    return resultado

# Função que calcula o cosseno de um ângulo em radianos
def cos_(angle):
    '''Calcula o cosseno de um ângulo em radianos.'''
    resultado = np.cos(angle)
    return resultado

# Função que calcula a tangente hiperbólica de um valor
def tanh_(value):
    '''Calcula a tangente hiperbólica de um valor.'''
    resultado = np.tanh(value)
    return resultado

# Bloco principal do programa
if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f'Função Radians: ', getdoc(radians_))
    print(f'Função Sin....: ', getdoc(sin_))
    print(f'Função Cos....: ', getdoc(cos_))
    print(f'Função Tanh...: ', getdoc(tanh_))
    input('\nPressione Enter para continuar...')

    resultado = radians_(180)
    print(f'\nResultado Função Radians: {resultado}')
    
    resultado1 = sin_(resultado)
    print(f'\nResultado Função Sin: {resultado1}')
    
    resultado2 = cos_(resultado)
    print(f'\nResultado Função Cos: {resultado2}')
    
    resultado3 = tanh_(resultado)
    print(f'\nResultado Função Tanh: {resultado3}')