# Crie um programa onde o usuário possa digitar vários
# valores numéricos e cadastre-os em uma lista. Caso
# o número já exista lá dentro, ele não será adicionado.
# No final, serão exibidos todos os valores únicos
# digitados, em ordem crescente.
lista = []
while True:
    num = int(input('Digite um valor: '))
    '''while num not in int:
        num = int(input('Digite um valor: '))'''
    if num not in lista:
        lista.append(num)
        print('Valor adicionado com sucesso...')
    else:
        print('Valor duplicado! Não vou adicionar...')
    perg = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    while perg not in 'SsNn':
        perg = str(input('Tente novamente! Quer continuar? [S/N] ')).upper().strip()[0]
    if perg == 'N':
        break
print('-=' * 40)
lista.sort()
print(f'Você digitou os valores {lista}')