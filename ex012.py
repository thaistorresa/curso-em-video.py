# Faça um algoritmo que leia o preço de um produto e mostre seu novo preço com 5% de desconto.
p = float(input('Preço do produto: R$'))
print('O preço original do produto é R$ {:.2f}, com desconto de 5% (R$ {:.2f}) fica por R$ {:.2f}.' .format(p, p*0.05, p*0.95))
