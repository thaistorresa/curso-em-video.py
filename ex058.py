# Melhore o jogo do desafio 028 onde o computador vai
# "pensar" em um número entre 0 e 10. Só que agora o
# jogador vai tentar adivinhar até acertar, mostrando
# no final quantos palpites foram necessários para
# vencer.
from random import randint
from time import sleep
print('-=' * 50)
print('Vou pensar em um número de 0 a 5, tente adivinhar em qual pensei...')
print('-=' * 50)
pc = randint(0, 5)
usu = int(input('Adivinhe o número: '))
plp = 0
print('Será que você acertou? tan tan tan ...')
sleep(3)
while usu != pc:
    usu = int(input('Sabia que você não lia mentes HAHAHA \nTente de novo: '))
    plp += 1
if pc == usu:
    print('Você é mesmo o bichão! Pensei em {} e você adivinhou!'.format(usu))
    plp += 1
print('Você tentou me vencer {} vezes.'.format(plp))