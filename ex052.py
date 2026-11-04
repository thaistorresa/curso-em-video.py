# Faça um programa que leia um número inteiro e diga
# se ele é ou não um número primo.
n = int(input('Digite um número: '))
for c in range(2,):
    if n % c != 0:
        print('É um número primo')
    else:
        print('Não é um número primo')
???????