'''
Array broadcasting example in NumPy.
Chama-se broadcasting porque o NumPy “propaga” os valores de array_a pelas linhas de array_b para conseguir somar arrays de formatos diferentes, sem você precisar repetir os valores manualmente.
[1,  3,  5,  7]
[1,  3,  5,  7]
+
[5,  5,  5,  5]
[10, 10, 10, 10]
'''
import numpy as np 

array_a = np.array([1, 3, 5, 7])
array_b = np.array([[5],
                    [10]])

array_c = array_a + array_b

print(array_c)

print(f'Tamanho do array_a: {array_a.size}')
print(f'Tamanho de cada elemento: {array_a.itemsize}')
print(f'Número de bytes do array: {array_a.nbytes}')
print(f'Tipo de dado dos elementos: {array_a.dtype}')
print(f'Número de dimensões: {array_a.ndim}')

print(f'\nTamanho do array_b: {array_b.size}')
print(f'Tamanho de cada elemento: {array_b.itemsize}')
print(f'Número de bytes do array: {array_b.nbytes}')
print(f'Tipo de dado dos elementos: {array_b.dtype}')
print(f'Número de dimensões: {array_b.ndim}')
