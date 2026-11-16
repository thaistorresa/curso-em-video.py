# Crie um programa que leia vários números inteiros
# O programa só vai parar quando o usuário digitar o
# valor 999, que é a condição de parada. No final,
# mostre quantos números foram digitados e qual foi a
# soma entre eles (desconsiderando o flag).
soma = 0
quant = 0
n = int(input('Digite um números inteiro: '))
while n != 999:
    n = int(input('Digite mais um números inteiro: '))
    quant += 1
    soma += n
print('Foram digitados {} números e a soma deles é {}.'.format(quant, soma - 999))