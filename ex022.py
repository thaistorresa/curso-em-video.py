# Crie um programa que leia o nome completo de uma pessoa e mostre:
# o nome com todas as letras maiúsculas
# o nome com todas as letras minúsculas
# quantas letras ao todo (sem considerar espaços)
# quantas letras tem o primeiro nome
nome = input('Qual seu nome completo? ')
# Podia simplesmente ter colocado .strip depois dos parenteses acima e a quantidade de letras ser len(nome) - nome.count(' ');
# e a quantidade de letras do primeiro nome ser nome.find(' ')
primeiro = nome.split()
print(nome.upper())
print(nome.lower())
print('Seu nome ao todo tem {} letras.' .format(len(''.join(primeiro))))
print('Seu primeiro nome é {} e tem {} letras.' .format(primeiro[0], len(primeiro[0])))
