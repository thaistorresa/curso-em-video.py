# Crie um programa que leia nome, ano de nascimento e
# carteira de trabalho e cadastre-os (com idade) em
# um dicionário se por acaso a CTPS for diferente de
# ZERO, o dicionário receberá também o ano de
# contratação e o salário. Calcule e acrescente, além
# da idade, com quantoss anos a pessoa vai se aposentar.
# considere 35 anos de contribuição
from datetime import date
dic = {}
dic['Nome'] = str(input('Nome: '))
dic['Idade'] = int(input('Ano de nascimento: '))
dic['Idade'] = date.today().year - dic['Idade']
dic['CTPS'] = int(input('Carteira de Trabalho (0 não tem): '))
if dic['CTPS'] != 0:
    dic['Contratação'] = int(input('Ano de Contratação: '))
    dic['salário'] = float(input('Salário: R$ '))
    dic['Aposentadoria'] = dic['Idade'] + (35 - (date.today().year - dic['Contratação']))
print('-=' * 40)
print(dic)
for c, v in dic.items():
    print(f'{c} tem o valor {v}')