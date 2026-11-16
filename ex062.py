# Melhore o desafio 061, perguntando para o usuário
# se ele quer mostrar mais alguns termos. O programa
# encerra quando ele disser que quer mostrar 0 termos
pri = int(input('Digite o primeiro termo: '))
r = int (input('Digite a razão: '))
c = 1
while c < 11:
    termo = pri + (c - 1) * r
    print(' -> ', end='')
    print(termo, end='')
    c += 1
    if c == 10:
        n = int(input('\nQuer mostrar mais quantos termos? '))
        if n != 0:
            while c < (n + c) + 1:
                termo2 = (pri + (c - 1) * r)
                print(' -> ', end='')
                print(termo2)
                c += 1
                n = int(input('Quer mostrar mais quantos termos? '))
