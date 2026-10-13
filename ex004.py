# Faça um programa que leia algo pelo teclado e mostre na tela
# o seu tipo primitivo e todas as informações possiveis sobre ele.
n = input('Quantos anos você tem?')
n2 = float(input('Quanto você pesa?'))
print(n.isnumeric())
print(n.isalpha())
print(n.isalnum())
print(n.isupper())
print(n.islower())
print(n.isprintable())
print(n.isspace())
print(type(n2))
