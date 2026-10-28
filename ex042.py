# Refaça o DESAFIO 035 dos triângulos, acrescentando o recurso de mostrar que tipo de triângulo será formado:
# - equilátero: todos os lados iguais
# - isósceles: dois lados iguais
# - escaleno: todos os lados diferentes
r1 = float(input('Digite o tamanho da primeira reta: '))
r2 = float(input('Digite o tamnho da segunda reta: '))
r3 = float(input('Digite o tamnho da terceira reta: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Com as retas de tamanhos {}, {} e {} podemos ter um triângulo, sendo ele '.format(r1, r2, r3), end='')
    if r1 != r2 == r3 or r2 != r1 == r3 or r3 != r1 == r2:
        print('\033[35mISÓSCELES\033[m')
    elif r1 != r2 != r3 != r1:
        print('\033[33mESCALENO\033[m')
    elif r1 == r2 == r3:
        print('\033[34mEQUILÁTERO\033[m')
else:
    print('Essas retas não podem formar um triângulo!')
