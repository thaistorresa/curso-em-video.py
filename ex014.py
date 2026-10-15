# Crie um programa que leia um número real qualquer pelo teclado e mostre na tela a sua porção inteira.
# Ex.: Digite um número: 6.127.
# O número 6.127 tem a parte inteira 6.
import random
from math import trunc
#n = random.normalvariate(1, 10)
n = float(input('Digite um número:'))
pi = trunc(n)
print('Digite um número: {}' .format(n))
print('O número {} tem a parte inteira {}' .format(n, pi))
