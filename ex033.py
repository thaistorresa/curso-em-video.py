# Faça um programa que leia três números e mostre qual é o maior e qual é o menor.
n1 = float(input('Digite um número: '))
n2 = float(input('Digite mais um número: '))
n3 = float(input('Digite outro número: '))
print('O maior número é {} e o menor é {}.'.format(max(n1, n2, n3), min(n1, n2, n3)))