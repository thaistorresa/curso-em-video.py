# Crie um programa que leia o nome de uma pessoa e diga se ela tem "Silva" no nome.
nome = str(input('Qual o seu nome? ').strip())
maxi = nome.upper()
print('{} tem Silva no seu nome, verdadeiro ou falso?' .format(nome), 'SILVA' in maxi)
