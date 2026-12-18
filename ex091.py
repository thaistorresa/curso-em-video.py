# Crie um programa onde 4 joadores joguem um dado e
# tenham resultados aleatórios. Guarde esses
# resultados em um dicionário. Nofinal coloque esse
# dicionário em ordem, sabendo que o vencedor tirou
# o maior número no dado.
from random import randint
from time import sleep
dic = {}
lista = []
dic['jogador1'] = randint(1, 6)
dic['jogador2'] = randint(1, 6)
dic['jogador3'] = randint(1, 6)
dic['jogador4'] = randint(1, 6)
print('Valores sorteados: ')
for c, v in dic.items():
    print(f'    O {c} tirou {v}')
    sleep(1)
print('Ranking dos jogadores:')
for v in dic.values():
    lista.append(v)
lista.sort(reverse=True)
for n, v in enumerate(lista):
    print(f'    {n + 1}º lugar:  com {v}')
    sleep(1)