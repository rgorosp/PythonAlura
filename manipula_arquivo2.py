'''
Manipula um arquivo de alunos e suas notas, gravando e lendo os dados.
'''
import os 

arquivo = "manipula_arquivo2.txt"
alunos = {'Pedro': 8.0, 'Maria': 10.0, 'Amilton': 7.5}

# Função para gravar os dados dos alunos no arquivo
def gravar():
    '''Grava os dados dos alunos no arquivo'''
    with open(arquivo, "w") as f:
        for nome, nota in sorted(alunos.items()):
            f.write(f"{nome},{nota}\n")

# Função para ler os dados dos alunos do arquivo
def leitura():
    '''Lê os dados dos alunos do arquivo'''
    with open(arquivo, "r") as f:
        for linha in f:
            print(linha, end="")

# Bloco principal do programa
if __name__ == "__main__":
    help(gravar)
    help(leitura)
    input("\nPressione qualquer tecla para continuar...")
    os.system("cls" if os.name == "nt" else "clear")
    gravar()
    leitura()
