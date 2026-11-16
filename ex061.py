# Refaça o desafio 051, lendo o primeiro termo e a
# razão de uma PA, mostrando os 10 primeiros termos
# da progressão usando a estrutura WHILE.
pri = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
c = 1
while c < 11:
    termo = pri + (c - 1) * r
    print(' -> ', end='')
    print(termo, end='')
    c += 1
print('Fim!')

'''
outra forma de resolver:
pri = int(input('Digite o priemiro termo: '))
r = int(input('Digite a razão: '))
termo = pri
c = 1
while c <=10:
    print('{} -> '.format(termo), end='')
    termo += razão
    c += 1
print('Fim!')
'''