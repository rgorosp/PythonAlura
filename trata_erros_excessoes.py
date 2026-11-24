'''
Este módulo contém exemplos de tratamento de erros e exceções em Python.
'''
import os

lista = []

def leitura():
    os.system("cls")
    while True:
        try:
            valor = float(input("Digite um número: "))
            lista.append(valor)
            dividir = float(input("Digite um número para dividir: "))
            resultado = valor / dividir
            print("Resultado da divisão:", resultado)
        except ValueError:
            print("Erro: valor inválido. Digite um número.")
        except ZeroDivisionError:
            print("Erro: divisão por zero não é permitida.")
        except IndexError:
            print("Erro: índice fora do intervalo.")
        except KeyboardInterrupt:
            print("Operação interrompida pelo usuário.")            
        finally:
            print("Lista atual:", lista)
        if input("Deseja continuar? (s/n): ").lower() != "s":
            imprimir()
            break

def imprimir():
    os.system("cls")
    print("\nLista final:")
    for i, valor in enumerate(lista, start=1):
        print(f"{i}: {valor}")

leitura()
