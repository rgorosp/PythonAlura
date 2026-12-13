'''
Programa que gera um array 1D aleatório, remove todos os zeros e exibe os valores únicos e uma visualização gráfica.
'''
import os
import numpy as np
import matplotlib.pyplot as plt

array_1D = np.random.choice(10, size=15, replace=True)

def remover_todos_zeros(array):
    '''Remove zeros do início, do meio e do fim do array.'''
    # trim_zeros cuida do início e do fim ('fb' = front e back)
    sem_bordas = np.trim_zeros(array, 'fb')
    # a máscara booleana remove os zeros que sobraram no meio
    return sem_bordas[sem_bordas != 0]

if __name__ == "__main__":
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f'Array 1D: {array_1D}')
    # trim_zeros remove apenas zeros no início e no fim do array.
    array_1D_trimmed = np.trim_zeros(array_1D)
    print(f'Array 1D após trim_zeros: {array_1D_trimmed}')
    array_1D_sem_zeros = remover_todos_zeros(array_1D)
    print(f'Array 1D sem nenhum zero: {array_1D_sem_zeros}')
    unique_values = np.unique(array_1D_sem_zeros)
    print(f'Valores únicos no array sem zeros: {unique_values}')
    plt.figure(figsize=(10, 5))
    plt.title('Array 1D sem zeros')
    plt.imshow(array_1D_sem_zeros.reshape(1, -1), cmap='viridis', aspect='auto')
    plt.show()

