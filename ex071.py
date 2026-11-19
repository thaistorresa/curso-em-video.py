# Crie um programa que simule o funcionamento de um
# caixa eletrônico. No início, pergunte ao usuário
# qual será o valor a ser sacado (número inteiro) e
# o programa vai informar quantas cédulas de cada
# valor serão entregues.
# OBS.: Considere que o caixa possui cédulas de R$50,
# R$20, R$10 e R$1.
print('=' * 30)
print('BANCO CEV')
print('=' * 30)
resto = cont = qnota = nota = 0
while True:
    valor = int(input('Que valor você quer sacar? R$'))
    cont += 1
    if valor % 50 == 0:
        nota = valor / 50
        qnota = 50
    if valor % 50 != 0:
        resto = valor // 50
        if resto % 20 == 0:
            nota = resto / 20
            qnota = 20
        if resto % 20 != 0:
            resto = valor // 20
            if resto % 10 == 0:
                nota = resto / 10
                qnota = 10
            if valor % 10 != 0:
                nota = valor
                qnota = 1
    if cont == 1:
        break
print(f'Total de {nota:.0f} cédulas de R${qnota}')
print('=' * 30)
print('Volte sempre ao BANCO CEV! Tenha um bom dia!')