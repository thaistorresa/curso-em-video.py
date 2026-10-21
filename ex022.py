# Crie um programa que leia o nome completo de uma pessoa e mostre:
# o nome com todas as letras maiúsculas
# o nome com todas as letras minúsculas
# quantas letras ao todo (sem considerar espaços)
# quantas letras tem o primeiro nome
nome = input('Qual seu nome completo? ')
primeiro = nome.split()
print(nome.upper())
print(nome.lower())
print(len(''.join(primeiro)))
print(len(primeiro[0]))
