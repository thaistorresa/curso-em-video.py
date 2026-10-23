# Faça um programa que leia um ano qualquer e mostre se ele é BISSEXTO.
from datetime import date
ano = int(input('Digite um ano ou se quiser o ano atual digite 0: '))
if ano == 0:
    ano = date.today().year
    print('O ano atual é {}'.format(ano))
if ano % 4 == 0 and ano % 100 != 0 or ano % 400 == 0:
    print('É um ano bissexto!')
else:
    print('Não é um ano bissexto!')