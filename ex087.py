# Aprimore o desafio anterior, mostrando no final:
# a) a soma de todos os valores pares digitados;
# b) a soma dos valores da terceira coluna;
# c) o maior valor da segunda linha.
matriz = []
linha = []
par = 0
for c in range(0,3):
    for l in range(0, 3):
        num = int(input(f'Digite um valor para [{c}, {l}]: '))
        linha.append(num)
        if num % 2 == 0:
            par += num
    matriz.append(linha[:])
    linha.clear()
print('-=' * 40)
print(f'[{matriz[0][0]:^3}][{matriz[0][1]:^3}][{matriz[0][2]:^3}]')
print(f'[{matriz[1][0]:^3}][{matriz[1][1]:^3}][{matriz[1][2]:^3}]')
print(f'[{matriz[2][0]:^3}][{matriz[2][1]:^3}][{matriz[2][2]:^3}]')
print('-=' * 40)
print(f'A soma dos valores pares é {par}')
print(f'A soma dos valores da terceira coluna é {matriz[0][2] + matriz[1][2] + matriz[2][2]}')
print(f'O maior valor da segunda linha é {max(matriz[1])}.')