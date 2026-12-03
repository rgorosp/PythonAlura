'''
Programa: Demonstração de operações com arrays 3D usando NumPy, incluindo criação, indexação, slicing, máscaras e alterações de valores.
'''
import numpy as np

# Criando um array 3D aleatório com semente fixa. O seed=1 garante reprodutibilidade
array_3D = np.random.default_rng(seed=1)

print(f'{array_3D}')

# Gerando um array 3D com distribuição normal, média 50 e desvio padrão 3
# loc=50 define a média da distribuição normal
# scale=3 define o desvio padrão da distribuição normal
# size=60 define o número total de elementos do array antes de ser remodelado para 3x5x4
array = array_3D.normal(loc=50, scale=3, size=60).reshape(3, 5, 4).round(3)
print(f'{array}')

print(f'Dado o Array acima, mostre qual foi os dados do segundo atleta: {array[1,2]}')
print(f'Dados da última coluna do primeiro atleta: {array[0,:,-1]}')
print(f'Dados do terceiro atleta nas linhas 1 e 3, coluna 1: {array[2,[1,3],1]}')
print(f'Dados da penúltima coluna de todos os atletas:\n {array[:,:,-2]}')

# Criando uma máscara para valores menores que 46 e extraindo esses valores do array
mask = array < 46
print(f'Máscara de valores menores que 46:\n{mask}')
array_menor_46 = array[mask]
print(f'Valores menores que 46:\n{array_menor_46}')

# Extraindo dados específicos usando slicing e indexação avançada
print(f'Dados da quarta linha de todos os atletas, colunas 0 e 1:\n{array[:,3,0:2]}')
print(f'Dados dos dois primeiros atletas:\n{array[0:2,:,1]}')
print(f'Dados do segundo atleta, penúltima linha, colunas ímpares a partir da coluna 1:\n{array[1,-2,1::2]}')

# Alterando valores específicos no array
array[2,1] = 99
print(f'Array completo:\n{array}')
array[0] += 0.5
print(f'Array completo após alteração do primeiro atleta:\n{array}')
