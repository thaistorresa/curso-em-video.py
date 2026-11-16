# Melhore o jogo do desafio 028 onde o computador vai
# "pensar" em um número entre 0 e 10. Só que agora o
# jogador vai tentar adivinhar até acertar, mostrando
# no final quantos palpites foram necessários para
# vencer.
from random import randint
from time import sleep
print('-=' * 50)
print('Vou pensar em um número de 0 a 10, tente adivinhar em qual pensei...')
print('-=' * 50)
pc = randint(0, 10)
usu = int(input('Adivinhe o número: '))
plp = 0
print('Será que você acertou? tan tan tan ...')
sleep(2)
while usu != pc:
    if usu > pc:
        usu = int(input('\033[31mSabia que você não lia mentes HAHAHA \n\033[33mTente um número menor: \033[m'))
        plp += 1
    if usu < pc:
        usu = int(input('\033[31mSabia que você não lia mentes HAHAHA \n\033[33mTente um número maior: \033[m'))
        plp += 1
if pc == usu:
    print('\033[32mVocê é mesmo o bichão! Pensei em {} e você adivinhou!\033[32m'.format(usu))
    plp += 1
print('Você fez {} palpites.'.format(plp))