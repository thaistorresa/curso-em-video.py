# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos dólares ela pode comprar.
# Considere US$1,00 = R$3,27
r = float(input('Digite quantos reais você têm: R$'))
print('Como você tem R$ {:.2f}, consegue comprar US${:.2f}' .format(r, r/3.27))
