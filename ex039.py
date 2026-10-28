# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade:
# - se ele ainda vai se alistar ao serviço militar.
# - se é a hora de se alistar.
# - se já passou do tempo do alistamento.
# Seu programa também deverá mostrar o tempo que falta ou que passou do prazo
from datetime import date
print('\033[1mNão sabe se precisa se alistar ou passou do prazo? Informe os dados abaixo e descubra!\033[m')
ano = int(input('Qual o ano que você nasceu? '))
idade = date.today().year - ano
if idade > 18:
    print('Você tem {} anos \nDeveria ter se alistado há {} anos, em {}'.format(idade, idade - 18, date.today().year - (idade - 18)))
elif idade == 18:
    print('Você tem {} anos \nChegou a sua hora! Você precisa se alistar, não perca tempo!'.format(idade))
elif idade <= 17:
    print('Você tem {} anos \nAinda não chegou a sua hora de se alistar, faltam {} anos. Fique ligado será em {}!'.format(idade, 18 - idade, date.today().year + (18 - idade)))
