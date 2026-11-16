# Faça um programa que leia um número qualquer e mostre
# o seu fatorial.
# Ex.: 5! = 5 x 4 x 3 x 2 x 1 = 120
from math import factorial
n = int(input('Digite um número: '))
u = 1
print('{}! = '.format(n), end='')
while u < n:
    print('{} x '.format(u), end='')
    u += 1
print('{} = '.format(n), end='')
print(factorial(n))


'''outra maneira de fazer:
n = int(input('Digite um número: '))
c = 0
produto = 1
print('Calculando {}! = '.format(n))
while c > 0:
    print('{}'.format(c))
    print(' x ' if c > 1 else ' = ', end='')
    produto *= c
    c -= 1
print('{}'.format(produto))
'''