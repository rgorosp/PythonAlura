'''
'''
import os # Importa o módulo os para interações com o sistema operacional
import numpy as np # Importa o módulo numpy com o alias np para facilitar o uso das funções do numpy
import matplotlib.pyplot as plt # Importa o módulo matplotlib.pyplot com o alias plt para criar gráficos
from inspect import getdoc # Importa a função getdoc do módulo inspect para obter a documentação de objetos

rng = np.random.default_rng(seed=5) # Cria um gerador de números aleatórios do NumPy. Seed=5 garante reprodutibilidade

scores = np.round(rng.normal(loc=7, scale=2, size=20), decimals=1)
# Arredonda as notas geradas para uma casa decimal
scores = np.clip(scores, a_min=0, a_max=10).reshape(5, 4) # Gera 20 notas aleatórias entre 0 e 10, com média 7 e desvio padrão 2

peso = np.array([0.2, 0.3, 0.4, 0.1]) # Define os pesos para cada coluna das notas

# Funções para calcular produtos escalares usando numpy
def dot_(a, b):
    '''Calcula o produto escalar entre os vetores a e b usando numpy.dot'''
    result = np.dot(a, b)
    return result

# Função para calcular o produto escalar conjugado usando numpy
def vdot_score(a, b):
    '''Calcula o produto escalar conjugado entre a terceira linha de a e o vetor b usando numpy.vdot'''
    linha = a[2, :] # Seleciona todas as colunas da terceira linha de a
    print(f"Linha selecionada: {linha}")
    result = np.vdot(linha, peso)
    return result

if __name__ == "__main__":
    os.system("cls" if os.name == "nt" else "clear") # Limpa a tela do terminal, compatível com Windows e Unix
    print("DOCUMENTAÇÃO:")
    print(f'Função dot_:\n{getdoc(dot_)}')
    print(f'Função vdot_score:\n{getdoc(vdot_score)}')
    input("\nPressione Enter para continuar...")
    print("\nNotas geradas:\n", scores) # Exibe as notas geradas no terminal
    print("Pesos:\n", peso) # Exibe os pesos definidos para cada coluna das notas

    dot_result = dot_(scores, peso) # Calcula o produto escalar entre as notas e os pesos
    print("Resultado do produto escalar:\n", dot_result) # Exibe o resultado do produto escalar no terminal
    vdot_result = vdot_score(scores, peso) # Calcula o produto escalar entre as notas geradas e o vetor [2]
    print("Resultado do produto escalar conjugado:\n", vdot_result) # Exibe o resultado do produto escalar conjugado no terminal