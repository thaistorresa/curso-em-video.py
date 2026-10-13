# Faça um programa que leia algo pelo teclado e mostre na tela
# o seu tipo primitivo e todas as informações possiveis sobre ele.
n = input('Escreva algo')
print('Qual tipo primitivo pertence?', type(n))
print('É formado apenas por números?', n.isnumeric())
print('É formado só por letras?', n.isalpha())
print('Possui letras e/ou números?', n.isalnum())
print('Está tudo em letras maiúsculas?', n.isupper())
print('Está tudo em letras minúsculas?', n.islower())
print('Está capitalizada?', n.istitle())
print('Pode ser impresso?', n.isprintable())
print('Só tem espaços?', n.isspace())

