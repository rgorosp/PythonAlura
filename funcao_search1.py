'''
Função utilizando search de busca usando expressões regulares.
'''
import re, os
frase = "Olá meu numero de telefone é (11) 91234-5678"
frase1 = "A placa do carro é AbC-1234"
frase2 = "Entre em contato pelo email exemplo@dominio.com"

# Função para leitura e busca de padrões nas frases definidas.
def leitura():
    '''Função que realiza a busca de padrões nas frases definidas e retorna os resultados.'''
    resultado = re.search(r"\(\d{2}\) \d{4,5}-\d{4}", frase)
    print(resultado)

    resultado1 = re.search(r"[A-Za-z]{3}-\d{4}", frase1)
    print(resultado1)

    resultado2 = re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", frase2)
    print(resultado2)
    return resultado, resultado1, resultado2

# Função para gravar os resultados encontrados em um arquivo.
def gravar_arquivo(resultado, resultado1, resultado2):
    '''Função que grava os resultados encontrados em um arquivo.'''
    with open("dados.txt", "w") as arquivo:
        arquivo.write(f"Telefone: {resultado.group()}\n")
        arquivo.write(f"Placa: {resultado1.group()}\n")
        arquivo.write(f"Email: {resultado2.group()}\n")

# Bloco principal do programa.
if __name__ == "__main__":
    help(leitura)
    help(gravar_arquivo)
    os.system("cls" if os.name == "nt" else "clear")
    dados = leitura()
    if None not in dados:
        gravar_arquivo(dados[0], dados[1], dados[2])
    else:
        print("Algum dado não foi encontrado.")