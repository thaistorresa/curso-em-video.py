# Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário com 15% de aumento.
s = float(input('Digite seu salário: R$'))
print('O salário é de R$ {:.2f}, porém com os 15% (R$ {:.2f}) de aumento ficou R$ {:.2f}' .format(s, s*0.15, s*1.15))
