# Escreva um programa que pergunte o salário de um funcionário e calcule o valor do seu aumento.
# Para salários superiores a R$1.250,00, calcule um aumento de 10%.
# Para os inferiores ou iguais, o aumento é de 15%.
s = float(input('Qual o seu salário? R$'))
if s > 1250:
    print('De acordo com o seu salário, você terá um aumento de {}, recebendo R${:.2f}.'.format(s * 10/100, s + (s * 10/100)))
else:
    print('De acordo com o seu salário, você terá um aumento de {}, recebendo R${:.2f}.'.format(s * 15/100, s + (s * 15/100)))
print('Parabéns!')