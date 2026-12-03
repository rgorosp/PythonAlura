'''
Valores inseridos pelo usuário serão armazenados em arrays NumPy.
'''
import numpy as np
array_lista = np.array([])
array_tupla = np.array([])
array_dicionario = np.array([])
array_conjunto = np.array([])

while True:
    entrada = input("Digite um valor (ou 'sair' para encerrar): ")
    if entrada.lower() == 'sair':
        break
    array_lista = np.append(array_lista, entrada)
    array_tupla = np.append(array_tupla, entrada)
    array_dicionario = np.append(array_dicionario, entrada)
    array_conjunto = np.append(array_conjunto, entrada)

print("\nArray Lista:", array_lista)
print("Array Tupla:", array_tupla)
print("Array Dicionário:", array_dicionario)
print("Array Conjunto:", array_conjunto)

print("\nArray Lista:", array_lista)
print("Array Tupla:", array_tupla)
print("Array Dicionário:", array_dicionario)
print("Array Conjunto:", array_conjunto)
