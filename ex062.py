# Melhore o desafio 061, perguntando para o usuário
# se ele quer mostrar mais alguns termos. O programa
# encerra quando ele disser que quer mostrar 0 termos
pri = int(input('Digite o primeiro termo: '))
r = int(input('Digite a razão: '))
termo = pri
cont = 1
mais = 10
total = 0
while mais != 0:
    total += mais
    while cont <= total:
        print('{} -> '.format(termo), end='')
        termo += r
        cont += 1
    print('Pausa')
    mais = int(input('Quer mostrar mais quantos termos? '))
print('Progressão finalizada com {} termos mostrados.'.format(cont))