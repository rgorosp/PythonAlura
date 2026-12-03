'''
Exemplos de operações com arrays do NumPy, incluindo broadcast.
'''
import numpy as np

array_a = np.array([0, 1, 2, 3])
array_b = np.array([])
array_c = np.array([3, 7.9, False])
array_d = np.array([10, 11, 12, 13])
array_e = np.array([1, 2, 3, 4])
broadcast = np.array([2])

array_a = np.append(array_a, 4)
print(id(array_a))

array_b = array_a.copy()
print(id(array_b), "\n")

for i in array_c:
    print(f'Valor: {i} - Tipo: {type(i)}')

resultado = array_d + array_e
print(f'\nSoma dos arrays: {resultado}')
resultado_broadcast = array_d + broadcast
print(f'Soma com broadcast: {resultado_broadcast}')

resultado_subtracao = array_d - array_e
print(f'\nSubtração dos arrays: {resultado_subtracao}')
resultado_subtracao_broadcast = array_d - broadcast
print(f'Subtração com broadcast: {resultado_subtracao_broadcast}')

resultado_multiplicacao = array_d * array_e
print(f'\nMultiplicação dos arrays: {resultado_multiplicacao}')
resultado_multiplicacao_broadcast = array_d * broadcast
print(f'Multiplicação com broadcast: {resultado_multiplicacao_broadcast}')

resultado_divisao = array_d / array_e
print(f'\nDivisão dos arrays: {resultado_divisao}')
resultado_divisao_broadcast = array_d / broadcast
print(f'Divisão com broadcast: {resultado_divisao_broadcast}', "\n")

