# Crie um programa que crie uma matriz de dimensão 3x3
# e preencha com valores lidos pelo teclado. No final,
# mostre a matriz na tela, com a formatação correta.
matriz = []
linha = []
for c in range(0,3):
    for l in range(0, 3):
        linha.append(int(input(f'Digite um valor para [{c}, {l}]: ')))
    matriz.append(linha[:])
    linha.clear()
print('-=' * 40)
print(f'[{matriz[0][0]:^3}][{matriz[0][1]:^3}][{matriz[0][2]:^3}]')
print(f'[{matriz[1][0]:^3}][{matriz[1][1]:^3}][{matriz[1][2]:^3}]')
print(f'[{matriz[2][0]:^3}][{matriz[2][1]:^3}][{matriz[2][2]:^3}]')