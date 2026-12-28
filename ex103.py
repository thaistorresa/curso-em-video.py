# Faça um programa que tenha uma função chamada ficha(),
# que receba dois prâmetros opcionais: o nome de um
# jogador e quantos gols ele marcou. O programa deverá
# ser capaz de mostrar a ficha do jogador, mesmo que
# algum dado não tenha sido informado corretamente.
def ficha(nome='<desconhecido>', gols=0):
    if nome.strip() == '':
        nome = '<desconhecido>'
        # ou ficha(nome='<desconhecido>')
    if gols == '':
        gols = 0
    return f'O jogador {nome} fez {gols} gol(s) no campeonato.'


# Programa Principal
print('-' * 50)
nome = str(input('Nome do Jogador: '))
gols = str(input('Número de Gols: '))
if gols != '' and not gols.isnumeric():
    gols = input('ERRO! Digite apenas números. \nNúmero de Gols: ')
print(ficha(nome, gols))