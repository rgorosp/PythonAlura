'''
Programa demonstrativo do uso de funções do NumPy em arrays 3D.
'''
import numpy as np

# Demonstração do uso da função take em arrays 3D do NumPy
# A função take permite selecionar elementos de um array com base em seus índices.
numpy_3D = np.arange(1, 25).reshape(2, 3, 4)
print(f'\nArray 3D original:\n{numpy_3D}')
print(f'\nElementos nos índices 0, 3 e 8:\n{numpy_3D.take(indices = [0, 3, 8])}')

# A função put permite modificar elementos de um array em posições específicas.
numpy_3D.put(indices = [0, 3, 8], values = [100, 200, 300])
print(f'\nArray 3D após o uso de put:\n{numpy_3D}')

# A função repeat permite repetir elementos de um array ao longo de um eixo específico.
print(f'\nArray 3D após o uso de repeat ao longo do eixo 0:\n{numpy_3D.repeat(repeats=2)}')
print(f'\nArray 3D após o uso de repeat ao longo do eixo 1:\n{numpy_3D.repeat(repeats=2, axis=1)}')

# A função sort permite ordenar os elementos de um array ao longo de um eixo específico.
print(f'\nArray 3D antes do uso de sort:\n{numpy_3D}')
print(f'\nArray 3D após o uso de sort:\n{np.sort(numpy_3D)}')
print(f'\nArray 3D após o uso de sort ao longo do eixo 0:\n{np.sort(numpy_3D, axis=0)}')
print(f'\nArray 3D após o uso de sort ao longo do eixo 1:\n{np.sort(numpy_3D, axis=1)}')
print(f'\nArray 3D após o uso de sort ao longo do eixo 2:\n{np.sort(numpy_3D, axis=2)}')

# A função argsort retorna os índices que ordenariam um array ao longo de um eixo específico.
print(f'\nArray 3D após o uso de argsort ao longo do eixo 0:\n{numpy_3D.argsort(axis=0)}')
print(f'\nArray 3D após o uso de argsort ao longo do eixo 1:\n{numpy_3D.argsort(axis=1)}')
print(f'\nArray 3D após o uso de argsort ao longo do eixo 2:\n{numpy_3D.argsort(axis=2)}')

# A função searchsorted retorna os índices nos quais os elementos devem ser inseridos para manter a ordem. Se a matriz não estiver ordenada, os resultados podem não ser corretos.
array_ordenado = np.sort(numpy_3D, axis=None)
print(f'\nArray 1D ordenado para o uso de searchsorted:\n{array_ordenado}')
print(f'\nÍndices retornados por searchsorted:\n{array_ordenado.searchsorted([101, 201, 30])}')

# A função diagonal retorna a diagonal principal de um array.
# A função diagonal retorna a diagonal principal de um array. Se o array for 2D, retorna a diagonal principal. Se for 3D ou superior, retorna a diagonal ao longo dos dois últimos eixos.
print(f'\nDiagonal do array ordenado:\n{np.diagonal(array_ordenado.reshape(4, 6))}')
