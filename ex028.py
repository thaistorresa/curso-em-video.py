# Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.
from random import randint
from time import sleep
num = int(randint(0, 5))
print('-=' * 50)
print('Vou pensar em um número de 0 a 5. Tente adivinhar em qual pensei...')
print('-=' * 50)
n = int(input('Adivinhe o número que estou pensando:'))
print('Será que acertou? tan tan tan...')
sleep(3)
if num == n:
    print('Uau! Você é mesmo o bichão que lê mentes!')
else:
    print('Sabia que você não era páreo! HAHAHA \n O número que pensei foi {}, tente novamente.'.format(num))