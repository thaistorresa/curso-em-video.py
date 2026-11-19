# Crie um programa que leia um nome e o preço de
# vários produtos. O programa deverá perguntar se o
# usuário vai continuar. No final, mostre:
# - qual é o total gasto na compra;
# - quantos produtos custam mais de R$1000
# - qual é o nome do produto mais barato
print('-' * 30)
print('{:^30}'.format('LOJA SUPER BARATÃO'))
print('-' * 30)
total = maisdemil = maisbarato = cont = 0
prodmaisbarato = ''
while True:
    produto = str(input('Nome do produto: ')).strip()
    preco = int(input('Preço: R$'))
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    total += preco
    cont += 1
    if cont == 1:
        maisbarato = preco
        prodmaisbarato = produto
    if preco < maisbarato:
        maisbarato = preco
        prodmaisbarato = produto
    if preco > 1000:
        maisdemil += 1
    if continuar in 'Nn':
        break
print('-' * 10, '{}'.format('FIM DO PROGRAMA'), '-' * 10)
print(f'O total da compra foi R${total:.2f}')
print(f'Temos {maisdemil} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {prodmaisbarato} que custa R${maisbarato:.2f}')