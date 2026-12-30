from ex115.lib.interface import *
from ex115.lib.arquivo import *
from time import sleep

arq = 'cursoemvideo.txt'

if not arquivoExiste(arq):
    criarArquivo(arq)

while True:
    try:
        resp = menu(['Ver pessoas cadastradas', 'Cadastrar nova Pessoa', 'Sair do Sistema'])
    except (ValueError, TypeError):
        print('\033[31mERRO: por favor, digite um número inteiro válido!')
    except KeyboardInterrupt:
        cabecalho('\nSaindo do sistema... Até logo!')
        break
    else:
        if resp == 1:
            lerArquivo(arq)
        elif resp == 2:
            cabecalho('NOVO CADASTRO')
            nome = str(input('Nome: '))
            idade = leiaInt('Idade: ')
            cadastrar(arq, nome, idade)
        elif resp == 3:
            cabecalho('Saindo do sistema... Até logo!')
            break
        else:
            print('\033[31mERRO! Digite uma opção válida!\033[m')
        sleep(2)
