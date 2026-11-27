# Crie um programa que tenha uma tupla única com nomes
# de produtos e seus respectivos preços, na sequência.
# No final, mostre uma listagem de preços, organizando
# os dados em forma tabular.
listagem = ('Lápis', 1.75, 'Borracha', 2, 'Caderno',
            15.9, 'Estojo', 25, 'Transferidor', 4.2,
            'Compasso', 9.99, 'Mochila', 120.32,
            'Canetas', 22.3, 'Livro', 34.9)
print('-' * 40)
print('{:^40}'.format('LISTAGEM DE PREÇOS'))
print('-' * 40)
print('{:.<30}R${:^10.2f}'.format(listagem[0], listagem[1]))
print('{:.<30}R${:^10.2f}'.format(listagem[2], listagem[3]))
print('{:.<30}R${:^10.2f}'.format(listagem[4], listagem[5]))
print('{:.<30}R${:^10.2f}'.format(listagem[6], listagem[7]))
print('{:.<30}R${:^10.2f}'.format(listagem[8], listagem[9]))
print('{:.<30}R${:^10.2f}'.format(listagem[10], listagem[11]))
print('{:.<30}R${:^9.2f}'.format(listagem[12], listagem[13]))
print('{:.<30}R${:^10.2f}'.format(listagem[14], listagem[15]))
print('{:.<30}R${:^10.2f}'.format(listagem[16], listagem[17]))
print('-' * 40)