# Crie um programa que gerencie o aproveitamento de
# um jogador de futebol. O programa vai ler o nome do
# jogador e quantas partidas ele jogou. Depois vai
# ler a quantidade de gols feitos em cada partida. No
# final, tudo isso será guardado em um dicionário,
# incluindo o total de gols feitos durante o
# campeonato.
gols = []
dic = {}
tot = 0
dic['Nome'] = str(input('Nome do Jogador: '))
quant = int(input('Quantas partidas ele jogou? '))
for p in range(0, quant):
    part = int(input(f'Quantos gols na partida {p}? '))
    tot += part
    gols.append(part)
dic['Gols'] = gols
dic['Total'] = tot
print('-=' * 40)
for c, v in dic.items():
    print(f'O campo {c} tem o valor {v}')
print('-=' * 40)
print(f'O jogador {dic['Nome']} jogou {quant} partidas.')
for i, g in enumerate(gols):
    print(f'    Na partida {i}, fez {g} gols.')
print(f'Foi um total de {tot} gols.')