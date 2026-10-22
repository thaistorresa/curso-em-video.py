# Faça um programa que leia o nome completo de uma pessoa, mostrando em seguida o primeiro e o último nome separadamente.
# Ex.: Ana Maria de Souza
# primeiro: Ana
# último: Souza
nome = input('Digite seu nome completo: ')
quant = nome.split()
q = int(len(quant))
print('Primeiro:', quant[0])
print('Último:', quant[q])