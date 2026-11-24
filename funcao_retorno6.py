'''
Este programa lê uma string e um número do usuário utilizando funções 
da biblioteca bibl_funcao_minha.
'''
import os
import bibl_funcao_minha as bfm

help(bfm.leitura_string)
help(bfm.leitura_float)
input("Pressione Enter para continuar...")
os.system("cls")
resultado_string = bfm.leitura_string("Digite uma string: ")
print(resultado_string)
resultado_float = bfm.leitura_float("Digite um número: ")
print(resultado_float)

os.system("pause")
