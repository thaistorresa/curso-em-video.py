# Refaça o desafio 009, mostrando a tabuada de um
# número que o usuário escolher, só que agora
# utilizando um laço for.
n = int(input('Escolha um número: '))
print('A tabuada do {} é: '.format(n))
for c in range(0, 11):
    print('{:2} x {} = {}'.format(c, n, n*c))
