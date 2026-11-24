'''
Busca telefones e emails em uma frase definida.
'''
import re, os

frase = (
	"Olá meu numero de telefone é (11) 91234-5678 e (22) 98765-4321 "
	"e meus emails são exemplo1@dominio.com e exemplo2@dominio.com"
)

# Função que procura telefones e emails na frase definida
def procurar():
    '''Função que realiza a busca de todos os telefones e emails na frase definida.'''
    telefones = re.findall(r"\(\d{2}\) \d{4,5}-\d{4}", frase)
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", frase)
    print("Telefones encontrados:", telefones)
    print("Emails encontrados:", emails)
    print(type(telefones))
    print(type(emails))
    return telefones, emails

# Executa a função de busca se o script for executado diretamente
if __name__ == "__main__":
    help(procurar)
    os.system('cls' if os.name == 'nt' else 'clear')
    telefones, emails = procurar()
    print("\nTelefones retornados:", telefones)
    print("Emails retornados:", emails)