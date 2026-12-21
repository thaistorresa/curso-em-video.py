# Crie um programa onde 4 joadores joguem um dado e
# tenham resultados aleatórios. Guarde esses
# resultados em um dicionário. No final, coloque esse
# dicionário em ordem, sabendo que o vencedor tirou
# o maior número no dado.
from random import randint
from time import sleep
from operator import itemgetter
dic = {}
lista = []
dic['jogador1'] = randint(1, 6)
dic['jogador2'] = randint(1, 6)
dic['jogador3'] = randint(1, 6)
dic['jogador4'] = randint(1, 6)
ranking = []
print('Valores sorteados: ')
for c, v in dic.items():
    print(f'    O {c} tirou {v}')
    sleep(1)
print('-=' * 40)
print('   == Ranking dos jogadores ==')
ranking = sorted(dic.items(), key=itemgetter(1), reverse=True)
for n, v in enumerate(ranking):
    print(f'    {n + 1}º lugar: {v[0]} com {v[1]}')
    sleep(1)
