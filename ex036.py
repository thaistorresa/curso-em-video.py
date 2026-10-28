# Escreva um programa para aprovar o empréstimo bancário para a compra de uma casa.
# O programa vai perguntar o valor da casa, o salário do comprador e em quantos anos ele vai pagar.
# Calcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o emprestimo será negado.
print('\033[1mQuer saber se seu empréstimo bancário para imóvel vai ser aprovado? \nInsira os dados abaixo para descobrir! \033[m')
casa = float(input('Qual o valor da casa? R$'))
salario = float(input('Qual o seu salário? R$'))
anos = int(input('Em quantos anos deseja quitar o empréstimo? '))
meses = anos * 12
parcela = casa / meses
if parcela > salario * 30/100:
    print('De acordo com os dados informados, o seu empréstimo foi {}NEGADO{}, pois a parcela mensal excede 30% do seu salário.'.format('\033[31m', '\033[m'))
else:
    print('Tenho uma boa notícia! \nSeu empréstimo foi {}APROVADO!{} \nA sua parcela mensal será de R${:.2f}. \nParabéns!'.format ('\033[32m', '\033[m', parcela))
