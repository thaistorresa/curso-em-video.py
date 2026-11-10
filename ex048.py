# Faça um programa que calcule a soma entre todos os
# números ímpares que são múltiplos de três e que se
# encontram no intervalo de 1 até 500.
print('A soma dos números ímpares e múltiplos de 3 no intervalo de 1 a 500 é')
soma = 0
contagem = 0
for c in range(3, 501, 3):
    if c % 2 != 0:
        soma += c
        contagem += 1
print('A soma de todos os {} valores é {}'.format(contagem, soma))
