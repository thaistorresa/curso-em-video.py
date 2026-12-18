# Crie um programa que leia nome, sexo e idade de
# várias pessoas, guardando os dados de cada pessoa
# em um dicionário e todos os dicionários em uma lista.
# No final, mostre:
# a) quantas pessoas foram cadastradas;
# b) a média de idade dos grupos;
# c) uma lista com todas as mulheres;
# d) uma lista com todas as pessoas com idade
# acima da média.
lista = []
dic = {}
quant = totid = 0
while True:
    dic['Nome'] = str(input('Nome: '))
    dic['Sexo'] = str(input('Sexo: [M/F] ')).upper().strip()[0]
    dic['Idade'] = int(input('Idade: '))
    totid += dic['Idade']
    lista.append(dic.copy())
    quant += 1
    continuar = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    if continuar in 'N':
        break
print('-=' * 40)
print(f'- O grupo tem {quant} pessoas.')
print(f'- A média de idade é {(totid/quant):.2f} anos.')
print(f'- As mulheres cadastradas foram:', end=' ')
for pessoa in lista:
    if pessoa['Sexo'] in 'F':
        print(pessoa['Nome'], end=' ')
print(f'\n- Lista das pessoas que estão acima da média: ')
for pessoa in lista:
    if pessoa['Idade'] > (totid/quant):
        for c, v in pessoa.items():
            print(f'{c} = {v}; ', end='')
        print()
print('\n<< ENCERRADO >>')