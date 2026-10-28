# Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu preço normal e condição de pagamento:
# - à vista dinheiro / cheque: 10% de desconto
# - à vista no cartão: 5% de desconto
# - em até 2x no cartão: preço normal
# - 3x ou mais no cartão: 20% de juros
preco = float(input('Qual o valor do produto? R$'))
pgm = int(input('\033[7;97mDinheiro ou cheque(0) | À vista no cartão(1) | Em 2x no cartão(2) | Em 3x ou mais no cartão(3)\033[m \nAnalisando as opções acima, selecione o número que corresponde a forma de pagamento:'))
if pgm == 0:
    print('De acordo com a forma de pagamento o valor a ser pago pelo produto é R${:.2f}'.format(preco - (preco * 10 / 100)))
elif pgm == 1:
    print('De acordo com a forma de pagamento o valor a ser pago pelo produto é R${:.2f}'.format(preco - (preco * 5 / 100)))
elif pgm == 2:
    print('De acordo com a forma de pagamento o valor a ser pago pelo produto é R${:.2f}'.format(preco))
elif pgm == 3:
    print('De acordo com a forma de pagamento o valor a ser pago pelo produto é R${:.2f}'.format(preco + (preco * 20 / 100)))
else:
    print('\033[31mOpção invalida, tente novamente!\033[m')