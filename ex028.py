# Escreva um programa que faça o computador "pensar" em um número inteiro entre 0 e 5
# e peça para o usuário tentar descobrir qual foi o número escolhido pelo computador.
# O programa deverá escrever na tela se o usuário venceu ou perdeu.
from random import randint
num = int(randint(0, 5))
n = int(input('Adivinhe o número que estou pensando:'))
if num == n:
    print('Uau! Você é mesmo o bichão que lê mentes!')
else:
    print('Sabia que você não era páreo! HAHAHA \n O número que pensei foi {}, tente novamente.'.format(num))