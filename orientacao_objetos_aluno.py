'''
Este arquivo contém exemplos de orientação a objetos em Python.
'''
import os
class Aluno:
    def __init__(self, nome, nota1, nota2):    
        self.nome = nome
        self.nota1 = nota1
        self.nota2 = nota2

    def media(self):
        '''Calcula a média das notas do aluno.'''
        return (self.nota1 + self.nota2) / 2 

    def Aprovado(self):
        '''Verifica se o aluno está aprovado ou reprovado.'''
        if self.media() >= 6:
            return "Aprovado"
        else:
            return "Reprovado"

help(Aluno.media)
help(Aluno.Aprovado)
input("Pressione Enter para continuar...")
os.system("cls" if os.name == "nt" else "clear")
aluno1 = Aluno("João", 7, 8)
print(
    f'{"*"*80}' + '\n'
    f'Nome: {aluno1.nome} \nNota 1: {aluno1.nota1} \nNota 2: {aluno1.nota2} '
    f'\nMédia: {aluno1.media()} \nSituação: {aluno1.Aprovado()}'
    + '\n' + f'{"*"*80}'
)
aluno2 = Aluno("Maria", 5, 6)
print(
    f'{"*"*80}' + '\n'
    f'Nome: {aluno2.nome} \nNota 1: {aluno2.nota1} \nNota 2: {aluno2.nota2} '
    f'\nMédia: {aluno2.media()} \nSituação: {aluno2.Aprovado()}'
    + '\n' + f'{"*"*80}'
)

input("Pressione Enter para sair...")