# Faça um programa que tenha uma função chamada ficha(),
# que receba dois prâmetros opcionais: o nome de um
# jogador e quantos gols ele marcou. O programa deverá
# ser capaz de mostrar a ficha do jogador, mesmo que
# algum dado não tenha sido informado corretamente.
def ficha(nome='<desconhecido>', gols=0):
    if nome == '':
        nome = '<desconhecido>'
    if gols != '' and not gols.isnumeric():
        gols = input('ERRO! Digite apenas números. \nNúmero de Gols: ')
    if gols == '':
        gols = 0
    return f'O jogador {nome} fez {gols} gol(s) no campeonato.'


print('-' * 50)
nome = input('Nome do Jogador: ')
gols = input('Número de Gols: ')
print(ficha(nome, gols))