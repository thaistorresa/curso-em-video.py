# Escreva um programa que leia um número n inteiro
# qualquer e mostre na tela os n primeiros elementos
# de uma Sequência de Fibonacci.
# Ex.: 0 -> 1 -> 1 -> 2 -> 3 -> 5 -> 8
print('-' * 50)
print('Sequência de Fibonacci')
print('-' * 50)
num = int(input('Digite quantos termos você quer mostrar: '))
t1 = 0
t2 = 1
cont = 3
print('~' * 50)
print(t1, '-> ', end='')
print(t2, '-> ', end='')
while cont <= num:
    t3 = t1 + t2
    cont += 1
    print(t3, '-> ', end='')
    t1 = t2
    t2 = t3
print('FIM')
print('~' * 50)