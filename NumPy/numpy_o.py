'''
Programa: Demonstração de operações com arrays 3D usando NumPy.
'''
import os 
import numpy as np

def array_3D(loc, scale, size):
    # Geração de um array 3D com distribuição normal usando NumPy.
    # loc define a média da distribuição, scale define o desvio padrão e size define o número total de elementos.
    # round arredonda os elementos do array para o número especificado de casas decimais.
    rng = np.random.default_rng()
    array_3D = rng.normal(loc=loc, scale=scale, size=size).reshape(3, 5, 4).round(3)
    print(f'\nArray 3D gerado:\n{array_3D}')
    return array_3D

def item_(array_3D):
    # Seleciona um item específico do array 3D usando o método item() do NumPy.
    print(f'\nSelecionar um item do array 3D: {array_3D.item(2,1,0)}')
    array_3D[2,1,0] = 49.900
    print(f'\nAlterado o Valor: {array_3D.item(2,1,0)}')

def array_s(array_3D):
    # Altera a forma do array 3D para (3, 20) usando reshape.
    array_3D.shape = (3, 20)
    return array_3D

def transpose_(array_3D):
    # transpose recebe os eixos do array: após array_s, ele tem 2 dimensões,
    # portanto os índices válidos são 0 e 1. Para o formato original 3D: 0, 1 e 2.
    array_t = array_3D.transpose(1, 0)
    return array_t

def sort_(array_3D):
    # Ordena os elementos do array 3D ao longo do último eixo.
    array_sorted = np.sort(array_3D, axis=-1)
    return array_sorted

def indice_(array_3D):
    # Seleciona elementos específicos do array 3D usando índices lineares.
    indices = array_3D.take(indices = [12, 25, 31, 40])
    return indices.reshape(2, 2)

def flatten_(array_3D):
    # Achata o array em 1D, mantendo a ordem dos elementos; flatten() não os ordena.
    return array_3D.flatten()

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    arr = array_3D(50,4,60)
    item_(arr) 
    arr_ = array_s(arr)
    print(f'\nArray 3D reshaped:\n{arr_}')
    arr_t = transpose_(arr) 
    print(f'\nArray 3D transposto:\n{arr_t}')
    print(f'\nApós transposição novo Shape: {arr_t.shape}')
    arr_s = sort_(arr_t)
    print(f'\nArray 3D ordenado:\n{arr_s}')
    arr_i = indice_(arr_s)
    print(f'\nItens selecionados pelos índices: \n{arr_i}')
    arr_f = flatten_(arr_s)
    print(f'\nArray 1D flatten:\n{arr_f}')
    print(f'\nShape do array 1D flatten: {arr_f.shape}')
