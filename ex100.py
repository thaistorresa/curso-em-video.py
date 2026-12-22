# Faça um programa que tenha uma lista chamada números
# e duas funções sorteia() e somaPar(). A primeira
# função vai sortear 5 números e vai colocá-los dentro
# da lista e a segunda função vai mostrar a soma entre
# todos os valores PARES sorteados pela função anterior.
from random import randint
from time import sleep
lista = []

def sorteia():
    for c in range(0, 5):
        lista.append(randint(0, 10))
    print(f'Sorteando 5 valores da lista: ', end='')
    for n in lista:
        print(n, end=' ')
        sleep(1)
    print('PRONTO!')
def somaPar(lista):
    soma = 0
    print(f'Somando os valores pares de {lista}, temos ', end='')
    for num in lista:
        if num % 2 == 0:
            soma += num
    print(soma)


# Programa Principal
sorteia()
somaPar(lista)