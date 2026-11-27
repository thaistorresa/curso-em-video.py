# Crie um programa que vai gerar cinco números
# aleatórios e colocar em uma tupla. Depois disso,
# mostre a listagem de números gerdos e também indique
# o menor e o maior valor que estão na tupla.
from random import randint
a = b = d = e = f = 0
maior = menor = 0
for c in range(1, 6):
    n = randint(0, 10)
    if c == 1:
        a = n
        maior = n
        menor = n
    elif c == 2:
        b = n
    elif c == 3:
        d = n
    elif c == 4:
        e = n
    elif c == 5:
        f = n
    if n > maior:
        maior = n
    if n < menor:
        menor = n
sorteados = (a, b, d, e, f)
print(f'Os valores sorteados foram: {sorteados}')
print(f'O maior valor sorteado foi {maior}')
print(f'O menor valor sorteado foi {menor}')
'''
n = ((randint(1, 10), (randint(1, 10), (randint(1, 10),
(randint(1, 10), (randint(1, 10))
print(f'Os valores sorteados foram: {n}')
print(f'O maior valor sorteado foi {max(n)}')
print(f'O menor valor sorteado foi {min(n)}')
'''