# Desenvolva um programa que leia quatro valores pelo
# teclado e guarde-os em uma tupla. No final, mostre:
# a) quantas vezes apareceu o valor 9;
# b) em que posição foi digitado o primeiro valor 3
# c) quais foram os números pares.
a = b = d = e = nove = 0
for c in range(1, 5):
    n = int(input('Digite um valor: '))
    if c == 1:
        a = n
    elif c == 2:
        b = n
    elif c == 3:
        d = n
    elif c == 4:
        e = n
    if n == 9:
        nove += 1
tupla = (a, b, d, e)
print(f'Você digitou os valores {tupla}')
print(f'O valor 9 apareceu {nove} vezes')
print(f'O valor 3 apareceu na {tupla.index(3) + 1}ª posição')
#print(f'Os valores pares digitados foram {}')