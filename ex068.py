# Faça um programa que jogue par ou ímpar com o
# computador. O jogo só será interrompido quando o
# jogador PERDER, mostrando o total de vitórias
# consecutivas que ele conquistou no final do jogo.
from random import randint
print('-=' * 30)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('-=' * 30)
resultado = ''
cont = 0
while True:
    pc = randint(0,10)
    usu = int(input('Diga um valor: '))
    soma = pc + usu
    escolha = ' '
    while escolha not in 'PpIi':
        escolha = str(input('Par ou ímpar? [P/I] ')).upper().strip()[0]
    print('-' * 30)
    if soma % 2 == 0:
        resultado = 'P'
        print(f'Você jogou {usu} e o computador {pc}. Total de {soma} DEU PAR')
    elif soma % 2 == 1:
        resultado = 'I'
        print(f'Você jogou {usu} e o computador {pc}. Total de {soma} DEU ÍMPAR')
    print('-' * 30)
    if escolha == resultado:
        cont += 1
        print('Você VENCEU!')
        print('Vamos jogar novamente...')
        print('-' * 30)
    elif escolha != resultado:
        break
print('Você PERDEU!')
print('-=' * 30)
print(f'GAME OVER! Você venceu {cont} vezes.')
