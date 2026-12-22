# Faça um programa que tenha uma função chamada área(),
# que receba as dimensões de um terreno retangular
# (largura e comprimento) e mostre a área do terreno.
def area(a, b):
    print(f'A área de um terreno {float(a):.1f}x{float(b):.1f} é de {a * b}m²')


# Programa Principal
print('Controle de Terrenos')
print('-' * 20)
a = float(input('LARGURA (m): '))
b = float(input('COMPRIMENTO (m): '))
area(a, b)