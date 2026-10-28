# Desenvolva um programa que leia o comprmento de três retas e diga ao usuário se elas podem ou não formar um triângulo.
a = float(input('Digite o tamanho da primeira reta: '))
b = float(input('Digite o tamanho da segunda reta: '))
c = float(input('Digite o tamanho da terceira reta: '))
if b - c < a < b + c and a - c < b < a + c and a - b < c < a + b:
    print('As três retas podem formar um triângulo!')
else:
    print('As três retas não podem formar um triângulo!')