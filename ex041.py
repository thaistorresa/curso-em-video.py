# A Conferederação Nacional de Natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade:
# - até 9 anos: MIRIM
# - até 14 anos: INFANTIL
# - até 19 anos: JUNIOR
# - até 20 anos: SÊNIOR
# - acima: MASTER
from datetime import date
ano = int(input('Qual seu ano de nascimento? '))
idade = date.today().year - ano
print('Você tem {} anos e faz parte da categoria:'.format(idade))
if idade <= 9:
    print('\033[33mMIRIM\033[m')
elif idade <= 14:
    print('\033[34mINFANTIL\033[m')
elif idade <= 19:
    print('\033[35mJUNIOR\033[m')
elif idade <= 20:
    print('\033[36mSÊNIOR\033[m')
else:
    print('\033[97mMASTER\033[m')