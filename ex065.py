# Crie um programa que leia vários números inteiros
# pelo teclado. No final da execução, mostre a média
# entre todos os valores e qual foi o maior e o menor
# valor lido. O programa deve perguntar ao usuário se
# ele quer ou não continuar a digitar valores.
maior = menor = quant = soma = media = 0
resp = 'S'
while resp in 'Ss':
    n = int(input('Digite um número: '))
    resp = str(input('Quer continuar? [S/N]')).strip().upper()[0]
    soma += n
    quant += 1
    if quant == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
media = soma / quant
print('A soma dos {} números escolhidos é {}.'.format(quant, soma))
print('A média deles é {}.'.format(media))
print('O maior deles é {} e o menor {}.'.format(maior, menor))
