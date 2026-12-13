'''
Programa de demonstração de operações com arrays NumPy (inserção, deleção e append)
'''
import os
import numpy as np
import matplotlib.pyplot as plt

array_1D = np.arange(0, 10) 
array_2D = np.arange(0,18).reshape(3,6)

print(f'Array 1D: {array_1D}')
print(f'Array 2D: \n{array_2D}')

# Funções de manipulação de arrays (inserção, deleção e append)
def insert_():
    global array_1D, array_2D, array_1D_0, array_2D_0, array_2D_1
    array_1D_0 = np.insert(array_1D, 3, -1)
    array_2D_0 = np.insert(array_2D, 1, -1, axis=1)
    array_2D_1 = array_2D.copy()
    array_2D_1 = np.insert(array_2D_0, 1,[-2,-3,-4], axis=1)
    array_1D_0 = array_1D.copy()

def delete_():
    global array_1D_0, array_2D_0, array_2D_1
    array_1D_0 = np.delete(array_1D_0, 9)
    array_2D_0 = np.delete(array_2D_0, 1, axis=0)
    array_2D_1 = np.delete(array_2D_1, 6, axis=1)

def append_():
    global array_1D_0, array_2D_0, array_2D_1
    array_1D_0 = np.append(array_1D_0, 10)
    array_2D_0 = np.append(array_2D_0, [[-5,-6,-7,-8,-9,-10,-11]], axis=0)
    array_2D_1 = np.append(array_2D_1, [[-11],[-12],[-13]], axis=1)

if __name__ == "__main__":
    insert_() 
    print(f'Array 1D_0 após inserção: {array_1D_0}')
    print(f'Array 2D_0 após inserção: \n{array_2D_0}')
    print(f'Array 2D_1 original após inserção: \n{array_2D_1}')
    delete_()
    print(f'Array 1D_0 após deleção: {array_1D_0}')
    print(f'Array 2D_0 após deleção: \n{array_2D_0}')
    print(f'Array 2D_1 após deleção: \n{array_2D_1}')
    append_()
    print(f'Array 1D_0 após append: {array_1D_0}')
    print(f'Array 2D_0 após append: \n{array_2D_0}')
    print(f'Array 2D_1 após append: \n{array_2D_1}')
