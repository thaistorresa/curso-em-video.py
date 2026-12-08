# Faça um programa que ajude um jogador da MEGA SENA
# a criar palpites. O programa vai perguntar quantos
# jogos serão gerados e vai sortear 6 números entre
# 1 e 60 para cada jogo, cadastrando tudo em uma
# lista composta.
from random import randint
print('-' * 50)
print(f'{'JOGA NA MEGA SENA':^50}')
print('-' * 50)
qt = int(input('Quantos jogos você quer que eu sorteie? '))
print(f'{'-=' * 10:^10} SORTEANDO {qt} JOGOS {'-=' * 10:^10}')
for jogo in range(1, qt + 1):
    lista = []
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
        if len(lista) == 6:
            break
    lista.sort()
    print(f'Jogo {jogo}: {lista}')
print(f'{'-=' * 10:^10} < BOA SORTE! > {'-=' * 10:^10}')