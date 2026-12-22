# Faça um programa que tenha uma função chamada
# contador(), que receba três parâmetros: inicio, fim
# e passo e realize a contagem.
# Seu programa tem que realizar três contagens através
# da função criada:
# a) de 1 até 10, de 1 em 1
# b) de 10 até 0, de 2 em 2
# c) uma contagem personalizada
from time import sleep
def contador(a, b, c):
    print('-=' * 30)
    if c == 0:
        if b < a:
            c -= 1
            print(f'Contagem de {a} até {b} de {-c} em {-c}')
        else:
            c += 1
            print(f'Contagem de {a} até {b} de {c} em {c}')
    elif c < 0:
        print(f'Contagem de {a} até {b} de {-c} em {-c}')
    else:
        print(f'Contagem de {a} até {b} de {c} em {c}')
    if c >= 0:
        for num in range (a, b+1, c):
            print(num, end=' ')
            sleep(1)
    else:
        for num in range (a, b-1, c):
            print(num, end=' ')
            sleep(1)
    print('FIM!\n')


contador(1, 10, 1)
contador(10, 0, -2)
print('-=' * 30)
print('Agora é a sua vez de personalizar a contagem!')
inicio = int(input('Início: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
if passo < 0:
    passo = -passo
if inicio > fim:
    contador(inicio, fim, -passo)
else:
    contador(inicio, fim, passo)