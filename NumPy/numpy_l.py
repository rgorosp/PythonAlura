'''
'''
import numpy as np

# Criando um array 3D com valores de 1 a 24 e reshape para 2x4x3
# função arange é usada para criar um array com valores sequenciais
array = np.arange(1, 25).reshape(2, 4, 3)
print(f'Array 3D criado com valores de 1 a 24:\n{array}')

# Convertendo o array 3D para uma lista Python
print(f'Array convertido para lista:\n{array.tolist()}')
print(f'Tipo do array convertido para lista: {type(array.tolist())}')
print(f'Tipo do array original: {type(array)}')

# A função item() retorna um único elemento do array com base no índice fornecido
print(f'Primeiro item do array (índice 14): {array.item(14)}')
print(f'Item específico do array (índice [1,3,0]): {array.item((1,3,0))}')

# A função itemset() permite alterar um único elemento do array com base no índice fornecido
print(f'Array antes de usar itemset: {array}')
array[1, 3, 0] = 99
print(f'Array após usar itemset para alterar o item (1,3,0) para 99: {array}')

# A função view() cria uma nova visualização do array, permitindo alterações que afetam o array original
array_view = array.view()
print(f'\nArray view criado a partir do array original:\n{array_view}')
array_view[0, 0, 0] = 0
print(f'Array view após alterar o item (0,0,0) para 0:\n{array_view}')
print(f'Array original após alteração na view:\n{array}')

# A função copy() cria uma cópia independente do array, alterações na cópia não afetam o array original
array_copy = array.copy()
print(f'\nArray copy criado a partir do array original:\n{array_copy}')
array_copy[0, 0, 0] = 100
print(f'Array copy após alterar o item (0,0,0) para 100:\n{array_copy}')
print(f'Array original após alteração na copy:\n{array}')

# A função reshape() permite alterar a forma do array sem modificar seus dados
array_reshaped = array.reshape(4, 6)
print(f'\nArray reshaped para 4x6:\n{array_reshaped}')
print(f'Array original após reshape (permanece inalterado):\n{array}')

# A função fill() preenche todos os elementos do array com um valor específico
array.fill(7)
print(f'\nArray após usar fill para preencher todos os elementos com 7:\n{array}')

