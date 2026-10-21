# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO"
nome = input('Digite o nome da cidade: ')
sto = nome.split()
print('A cidade {} começa com Santo, verdade ou mentira?'.format(nome), 'Santo' in sto[0])
