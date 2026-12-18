# -*- coding: utf-8 -*-
'''
Visualizacao bonita e elegante da raiz cubica dos valores (linha 31 do numpy_8.py)
Usa matplotlib com design moderno e cores harmoniosas
'''

import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.colors import TwoSlopeNorm
from mpl_toolkits.axes_grid1 import make_axes_locatable

rng = np.random.default_rng(seed=42)
array_original = rng.integers(low=-10, high=10, size=20).reshape(4, 5)
array_raiz_cubica = np.cbrt(array_original)

# Configurar estilo moderno
plt.style.use('seaborn-v0_8-darkgrid')
fig = plt.figure(figsize=(14, 6))
fig.suptitle('Analise da Raiz Cubica - Transformacao de Dados', 
             fontsize=16, fontweight='bold', color='#2c3e50', y=0.98)

# Paleta de cores harmoniosa (divergente para valores positivos e negativos)
# Azul para negativos, branco para zero, laranja/vermelho para positivos
vmin = np.min([array_original.min(), array_raiz_cubica.min()])
vmax = np.max([array_original.max(), array_raiz_cubica.max()])
vcenter = 0
norm = TwoSlopeNorm(vmin=vmin, vcenter=vcenter, vmax=vmax)

# ============ SUBPLOT 1: Array Original =============
ax1 = plt.subplot(1, 2, 1)
im1 = ax1.imshow(array_original, cmap='RdBu_r', norm=norm, aspect='auto')

# Adicionar valores nas celulas
for i in range(array_original.shape[0]):
    for j in range(array_original.shape[1]):
        valor = array_original[i, j]
        cor_texto = 'white' if abs(valor) > 5 else 'black'
        ax1.text(j, i, f'{int(valor)}', ha='center', va='center',
                color=cor_texto, fontweight='bold', fontsize=11)

ax1.set_title('Valores Originais', fontsize=13, fontweight='bold', pad=12, color='#34495e')
ax1.set_xlabel('Coluna', fontsize=11, color='#34495e')
ax1.set_ylabel('Linha', fontsize=11, color='#34495e')
ax1.set_xticks(range(array_original.shape[1]))
ax1.set_yticks(range(array_original.shape[0]))
ax1.set_xticklabels(range(array_original.shape[1]))
ax1.set_yticklabels(range(array_original.shape[0]))

# Colorbar para o primeiro heatmap
divider1 = make_axes_locatable(ax1)
cax1 = divider1.append_axes("right", size="5%", pad=0.1)
cbar1 = plt.colorbar(im1, cax=cax1)
cbar1.set_label('Valor', fontsize=10, color='#34495e')

# ============ SUBPLOT 2: Raiz Cubica =============
ax2 = plt.subplot(1, 2, 2)
im2 = ax2.imshow(array_raiz_cubica, cmap='RdBu_r', norm=norm, aspect='auto')

# Adicionar valores nas celulas
for i in range(array_raiz_cubica.shape[0]):
    for j in range(array_raiz_cubica.shape[1]):
        valor = array_raiz_cubica[i, j]
        cor_texto = 'white' if abs(valor) > 1.5 else 'black'
        ax2.text(j, i, f'{valor:.2f}', ha='center', va='center',
                color=cor_texto, fontweight='bold', fontsize=10)

ax2.set_title('Raiz Cubica (x)^(1/3)', fontsize=13, fontweight='bold', pad=12, color='#34495e')
ax2.set_xlabel('Coluna', fontsize=11, color='#34495e')
ax2.set_ylabel('Linha', fontsize=11, color='#34495e')
ax2.set_xticks(range(array_raiz_cubica.shape[1]))
ax2.set_yticks(range(array_raiz_cubica.shape[0]))
ax2.set_xticklabels(range(array_raiz_cubica.shape[1]))
ax2.set_yticklabels(range(array_raiz_cubica.shape[0]))

# Colorbar para o segundo heatmap
divider2 = make_axes_locatable(ax2)
cax2 = divider2.append_axes("right", size="5%", pad=0.1)
cbar2 = plt.colorbar(im2, cax=cax2)
cbar2.set_label('Valor', fontsize=10, color='#34495e')

# Ajustar layout e adicionar margem
plt.tight_layout()
plt.subplots_adjust(top=0.92, hspace=0.3)

# Salvar figura
home = os.path.expanduser("~")
output_path = os.path.join(home, r"OneDrive\Área de Trabalho\PythonAlura\NumPy\grafico_raiz_cubica.png")
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print('[OK] Grafico salvo em: ' + output_path)

# Nao mostrar a janela em modo batch
# plt.show()

# Exibir estatisticas
print('\n' + '='*60)
print('ANALISE DA RAIZ CUBICA')
print('='*60)
print(f'\nArray Original:\n{array_original}')
print(f'\nRaiz Cubica:\n{array_raiz_cubica}')
print(f'\nEstatisticas:')
print(f'  Valor min (original): {array_original.min()}')
print(f'  Valor max (original): {array_original.max()}')
print(f'  Valor min (raiz cubica): {array_raiz_cubica.min():.4f}')
print(f'  Valor max (raiz cubica): {array_raiz_cubica.max():.4f}')
print(f'  Media (original): {array_original.mean():.4f}')
print(f'  Media (raiz cubica): {array_raiz_cubica.mean():.4f}')
print('='*60)
