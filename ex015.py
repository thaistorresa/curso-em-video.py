# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado e a quantidade de dias pelos quais ele foi alugado.
# Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
km = float(input('Quantos Km foram percorridos?'))
d = int(input('Em quantos dias?'))
p = (d * 60) + (km * 0.15)
print('Sabendo que o carro percorreu {}km em {} dias, o valor a pagar é R${:.2f}.' .format(km, d, p))