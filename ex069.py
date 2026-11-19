# Crie um programa que leia a idade e o sexo de
# várias pessoas. A cada pessoa cadastrada, o
# programa deverá perguntar se o usuário quer ou não
# continuar. No final, mostre:
# - quantas pessoas tem mais de 18 anos
# - quantos homens foram cadastrados
# - quantas mulheres tem menos de 20 anos
homem = mulher = maisdezoito = menosvinte = 0
while True:
    print('-' * 50)
    print('CADASTRE UMA PESSOA')
    print('-' * 50)
    idade = int(input('Idade: '))
    sexo = ' '
    while sexo not in 'MmFf':
        sexo = str(input('Sexo: [M/F] ')).upper().strip()[0]
    print('-' * 50)
    continuar = ' '
    while continuar not in 'SN':
        continuar = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    if sexo == 'F':
        if idade < 20:
            mulher += 1
            menosvinte += 1
    if idade >= 18:
        maisdezoito += 1
    if sexo == 'M':
        homem += 1
    if continuar in 'Nn':
        break
print('FIM DO PROGRAMA')
print(f'Total de pessoas com mais 18 anos: {maisdezoito}')
print(f'Ao todo temos {homem} homens cadastrados')
print(f'E temos {menosvinte} mulheres com menos de 20 anos.')