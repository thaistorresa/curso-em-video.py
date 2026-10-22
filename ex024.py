# Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome "SANTO"
nome = str(input('Digite o nome da cidade: ').strip())
maxi = nome.upper()
sto = maxi.split()
print('A cidade {} começa com Santo, verdade ou mentira?'.format(nome), 'SANTO' in sto[0])
# ou print(nome[:5].upper() == 'SANTO')