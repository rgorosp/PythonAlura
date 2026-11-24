"""
Este módulo contém exemplos de manipulação de arquivos em Python:
leitura linha a linha, leitura completa e gravação de novas linhas.
"""
import os

# Caminho do arquivo usado em todas as funções.
# O prefixo r (raw string) evita ter que duplicar as barras invertidas.
ARQUIVO = r"C:\Arquivos\STUDENT.txt"


def limpar_tela():
    """Limpa o terminal (Windows ou Linux/Mac)."""
    # os.name vale "nt" no Windows; nos outros sistemas o comando é "clear".
    os.system("cls" if os.name == "nt" else "clear")


def ler_linha_a_linha(caminho=ARQUIVO):
    """Lê o arquivo linha por linha e exibe cada uma na tela."""
    # O "with" fecha o arquivo automaticamente ao final do bloco.
    # encoding="utf-8" garante que acentos sejam lidos corretamente.
    with open(caminho, "r", encoding="utf-8") as arquivo:
        # Percorrer o arquivo diretamente lê uma linha por vez,
        # sem carregar o arquivo inteiro na memória.
        for linha in arquivo:
            # strip() remove a quebra de linha (\n) do final.
            print(linha.strip())


def ler_tudo(caminho=ARQUIVO):
    """Lê o arquivo inteiro de uma só vez e exibe na tela."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        # read() devolve todo o conteúdo do arquivo como uma única string.
        conteudo = arquivo.read()
    print(conteudo)


def gravar(caminho=ARQUIVO):
    """Pede textos ao usuário e os adiciona ao final do arquivo."""
    while True:
        resposta = input("Deseja adicionar uma nova linha ao arquivo? (s/n) ")

        # Qualquer resposta diferente de "s" encerra o laço.
        if resposta.strip().lower() != "s":
            break

        # O texto é pedido ANTES de abrir o arquivo,
        # para não deixá-lo aberto enquanto o usuário digita.
        texto = input("Digite o texto a ser adicionado: ").strip()

        # Texto vazio não é gravado; volta para o início do laço.
        if not texto:
            print("Texto vazio não foi adicionado.")
            continue

        # Modo "a" (append): grava no final do arquivo sem apagar o conteúdo.
        with open(caminho, "a", encoding="utf-8") as arquivo:
            arquivo.write(texto + "\n")
        print("Nova linha adicionada ao arquivo.")


def main():
    """Executa os exemplos de leitura e gravação em sequência."""
    limpar_tela()
    try:
        print("\nLeitura linha a linha:")
        ler_linha_a_linha()

        print("\nLeitura completa:")
        ler_tudo()

        print("\nGravação:")
        gravar()
    except FileNotFoundError:
        # Mensagem amigável caso o arquivo ou a pasta não existam.
        print(f"Arquivo não encontrado: {ARQUIVO}")


# Só executa o main() quando o arquivo é rodado diretamente
# (python manipula_arquivo1.py), e não quando é importado por outro módulo.
if __name__ == "__main__":
    main()
