# Desenvolva um programa que leia o primeiro termo e
# a razão de uma PA. No final, mostre os 10 primeiros
# termos dessa progressão.
p = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão da PA: '))
decimo = (p + (10 - 1) * r) + 1
print('Os primeiros 10 termos dessa PA são')
for c in range(p, decimo, r):
        print('->', c, end=' ')
print('FIM!')