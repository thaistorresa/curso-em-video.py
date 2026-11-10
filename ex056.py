# Desenvolva um programa que leia o nome, idade e
# sexo de 4 pessoas. No final do programa, mostre:
# - a média de idade do grupo;
# - qual é o nome do homem mais velho;
# - quantas mulheres têm menos de 20 anos.
somaidade = 0
contmulher = 0
maisvelho = 0
nomevelho = ''
for c in range(1, 5):
    nome = str(input('Qual o seu nome? '))
    idade = int(input('Quantos anos você tem? '))
    sexo = str(input('Sexo [M/F]: ')).upper()
    somaidade += idade
    if sexo == 'M':
        if c == 1:
            maisvelho = idade
            nomevelho = nome
        if idade > maisvelho:
            maisvelho = idade
            nomevelho = nome
    if sexo == 'F':
        if idade < 20:
            contmulher += 1
media = somaidade / 4
print('A média de idade do grupo é {:.1f} anos.'.format(media))
print('O nome do homem mais velho é {} com {} anos.'.format(nomevelho, maisvelho))
print('No grupo, existem {} mulheres menores de 20 anos.'.format(contmulher))
