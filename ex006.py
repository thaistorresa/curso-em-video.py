# Crie um algoritmo que leia um número e mostre o seu dobro, triplo e a raíz quadrada.
n = int(input('Escolha um número:'))
print('O número escolhido foi o {}, o seu dobro é {}, o triplo é {} e a sua raíz quadrada é {:.0f}' .format(n, n*2, n*3, n**(1/2)))
