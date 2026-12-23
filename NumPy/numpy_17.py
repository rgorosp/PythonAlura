'''
'''
import os # importa o módulo os para interações com o sistema operacional
import numpy as np # importa o módulo numpy para operações matemáticas e manipulação de arrays
import matplotlib.pyplot as plt # importa o módulo matplotlib.pyplot para criação de gráficos
from inspect import getdoc # importa a função getdoc do módulo inspect para obter a documentação de objetos Python
import sklearn # importa o módulo sklearn para aprendizado de máquina

array_1 = np.array([1, 2, 3, 4, 5])
array_2 = np.array([6, 7, 8, 9, 10])

# Função para salvar um array em um arquivo binário .npy
def save_(array):
    '''Salva um array em um arquivo binário .npy'''
    return np.save('array.npy', array) # salva o array em um arquivo .npy

# Função para salvar múltiplos arrays em um arquivo binário .npz
def savez_(filename, array1, array2):
    '''Salva múltiplos arrays em um arquivo binário .npz'''
    return np.savez(filename, array1, array2) # salva os arrays em um arquivo .npz

# Função para salvar múltiplos arrays em um arquivo binário .npz comprimido
def savez_compressed(filename, array1, array2):
    '''Salva múltiplos arrays em um arquivo binário .npz comprimido'''
    return np.savez_compressed(filename, array1, array2) # salva os arrays em um arquivo .npz comprimido

# Função para salvar múltiplos arrays em um arquivo de texto
def savetxt_(filename, array1, array2):
    '''Salva múltiplos arrays em um arquivo de texto'''
    return np.savetxt(filename, np.column_stack((array1, array2))) # salva os arrays em um arquivo de texto

if __name__ == '__main__':
    os.system('cls' if os.name == 'nt' else 'clear')
    # Limpa a tela antes de exibir a documentação e os dados dos arrays
    print("DOCUMENTAÇÃO:")
    print(f"Função save_: {getdoc(save_)}")
    print(f"Função savez_: {getdoc(savez_)}")
    print(f"Função savez_compressed: {getdoc(savez_compressed)}")
    print(f"Função savetxt_: {getdoc(savetxt_)}")
    input("Pressione Enter para continuar...")

    # Exibe os dados dos arrays antes de salvá-los
    print(f'\nDados do array_1: {array_1}')
    print(f'Dados do array_2: {array_2}')

    # Salva o array_1 em um arquivo .npy e exibe seu conteúdo
    resultado = save_(array_1)
    conteudo = np.load('array.npy') # carrega o conteúdo do arquivo binário
    print(f'\nConteudo do Array salvo: {conteudo}')

    # Salva múltiplos arrays em um arquivo .npz e exibe seu conteúdo
    resultado1 = savez_('arrays.npz', array_1, array_2) # salva múltiplos arrays em um arquivo .npz
    conteudo_npz = np.load('arrays.npz') # carrega o conteúdo do arquivo .npz
    print(f'\nConteudo do arquivo .npz: {conteudo_npz.files}') # imprime os nomes dos arrays salvos no arquivo .npz
    for array_name in conteudo_npz.files:
        print(f'{array_name}: {conteudo_npz[array_name]}') # imprime o conteúdo de cada array no arquivo .npz

    # Salva múltiplos arrays em um arquivo .npz comprimido e exibe seu conteúdo
    resultado2 = savez_compressed('arrays_compressed.npz', array_1, array_2)
    conteudo_compressed = np.load('arrays_compressed.npz') # carrega o conteúdo do arquivo .npz comprimido
    print(f'\nConteudo do arquivo .npz comprimido: {conteudo_compressed.files}') # imprime os nomes dos arrays salvos no arquivo .npz comprimido
    for array_name in conteudo_compressed.files:
        print(f'{array_name}: {conteudo_compressed[array_name]}') # imprime o conteúdo de cada array no arquivo .npz comprimido

    # Salva múltiplos arrays em um arquivo de texto e exibe seu conteúdo em ordem ascendente
    resultado3 = savetxt_('arrays.txt', array_1, array_2) # salva os arrays em um arquivo de texto
    conteudo_txt = np.loadtxt('arrays.txt').T  # exibe cada coluna como uma linha
    print(f'\nConteudo do arquivo de texto: \n{conteudo_txt}') # imprime o conteúdo ordenado do arquivo de texto

