'''
Função que busca URLs, CEPs e números em uma frase definida.
'''
import re, os

frase = "Visite https://www.exemplo.com ou vá ao endereço Rua das Flores, " \
        "Número: 1000, Cep: 01001-000. " \
        "Para mais informações, consulte http://portal.exemplo.com.br."

# Função de leitura que busca URLs, CEPs e números na frase definida.
def leitura():
    '''Função que realiza a busca de URLs, CEPs e números na frase definida.'''
    urls = re.findall(r"https?://[^\s]+", frase)
    ceps = re.findall(r"\d{5}-\d{3}", frase)
    numeros = re.findall(r"Número:\s*(\d+)", frase)
    print("URLs encontradas:", urls)
    print("CEPs encontrados:", ceps)
    print("Números encontrados:", numeros)
    return urls, ceps, numeros

# Execução principal do script.
if __name__ == "__main__":
    help(leitura)
    os.system('cls' if os.name == 'nt' else 'clear')
    urls, ceps, numeros = leitura()
    print("\nURLs retornadas:", urls)
    print("CEPs retornados:", ceps)
    print("Números retornados:", numeros)
    print(type(urls))
    print(type(ceps))
    print(type(numeros))
