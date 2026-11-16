# Crie um programa que leia vários números inteiros
# pelo teclado. No final da execução, mostre a média
# entre todos os valores e qual foi o maior e o menor
# valor lido. O programa deve perguntar ao usuário se
# ele quer ou não continuar a digitar valores.
maior = 0
menor = 0
quant = 0
soma = 0
media = 0
n = int(input('Digite um número: '))
q = str(input('Quer continuar? [S/N]')).strip().upper()
while q not in 'Nn':
    n = int(input('Digite um número: '))
    q = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    soma += n
    quant += 1
    media = soma / quant
print('A soma dos {} números escolhidos é {}.'.format(quant, soma))
print('A média deles é {:.1f}.'.format(media))
# print('O maior deles é {} e o menor {}.'.format(max(todos), min(todos)))
