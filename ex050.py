# Desenvolva um programa que leia seis números
# inteiros e mostre a soma apenas daqueles que forem
# pares. Se o valor digitado for ímpar, desconsidere-o
s = 0
for c in range(0, 6):
    n = int(input('Digite um número: '))
    s += (n % 2 == 0)
print(s)
if s % 2 == 0:
    print('A soma dos valores pares é {}.'.format(s))
????