# Crie um pequeno sistema modularizado que permita
# cadastrar pessoas pelo seu nome e idade em um
# arquivo de texto simples. O sistema só vai ter 2
# opções: cadastrar uma nova pessoa e listar todas as
# pessoas cadastradas.
from time import sleep

def linha(tam=40):
    print('-' * tam)

def cabecalho(txt):
    linha()
    print(txt.center(40))
    linha()

def leiaInt(digite):
    while True:
        try:
            num = int(input(digite))
        except (ValueError, TypeError):
            (print(f'\033[31mERRO! Digite um número inteiro válido.\33[m'))
            continue
        else:
            return num

def menu(lista):
    cabecalho('MENU PRINCIPAL')
    c = 1
    for item in lista:
        print(f'\033[33m{c} - \033[34m{item}\033[m')
        c += 1
    linha()
    opc = leiaInt('\033[32mSua Opção: \033[m')
    return opc

