'''
Programa: Demonstração de operações de reshape, transpose, swapaxes, flatten, ravel e squeeze em arrays 3D do NumPy
'''
import numpy as np

# Cria um array 3D com valores de 1 a 24
array_3D = np.arange(1, 25).reshape(2, 3, 4)
print(array_3D)

# Usa-se -1 para que o NumPy calcule automaticamente a dimensão correspondente
# das linhas
print(array_3D.reshape(4, -1, 2))

# O -1 também pode ser usado na última dimensão, que será calculada automaticamente
# as colunas
print(array_3D.reshape(2, 3, -1))
print(array_3D.shape)

# Transpõe o array 3D, alterando a ordem das dimensões
# 2, 1, 0 seria o índice das dimensões na nova ordem
# Ou seja, a dimensão 2 se torna a primeira, a dimensão 1 permanece no 
# meio e a dimensão 0 se torna a última
print(f'Função transpose:\n{array_3D.transpose(2, 1, 0)}')

# Troca os eixos 0 e 2 do array 3D
print(f'\nFunção swapaxes:\n{array_3D.swapaxes(1, 0)}')

# Mostra o array original após o reshape para 2x3x4
print(f'\nFunção reshape:\n{array_3D.reshape(2, 3, 4)}')

# Mostra o array original após o reshape para 2x3x4, mas agora achatado em 1D
print(f'\nFunção flatten:\n{array_3D.flatten()}\nTipo de dado:\n{array_3D.flatten().dtype}')

# Mostra o array original achatado em 1D usando ravel, que retorna uma visão do array original quando possível
print(f'\nFunção ravel:\n{array_3D.ravel()}\nTipo de dado:\n{array_3D.ravel().dtype}')

# squeeze aceita axis=None (padrão), um inteiro ou uma tupla de eixos.
# Os eixos informados precisam ter tamanho 1; como array_3D tem forma (2, 3, 4),
# use o padrão aqui (não há dimensões de tamanho 1 para remover).
print(f'\nFunção squeeze:\n{array_3D.squeeze(axis=None)}')
