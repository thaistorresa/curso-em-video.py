# Crie um programa que leia dois valores e mostre um
# menu na tela:
# [1] somar
# [2] multiplicar
# [3] maior
# [4] novos números
# [5] sair do programa
# Seu programa deverá realizar a operação solicitada
# em cada caso.
pri = float(input('Digite um número: '))
seg = float(input('Digite outro número: '))
print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
menu = int(input('Resposta: '))
while menu in [1, 2, 3, 4]:
    if menu == 1:
        soma = pri + seg
        print('\33[32mA soma dos números {} e {} é {}.\33[m'.format(pri, seg, soma))
        print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
        menu = int(input('Resposta: '))
    if menu == 2:
        multi = pri * seg
        print('\33[32mA multiplicação dos números {} e {} é {}.\33[m'.format(pri, seg, multi))
        print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
        menu = int(input('Resposta: '))
    if menu == 3:
        if pri > seg:
            print('\33[32mO maior número entre os escolhidos é {}.\33[m'.format(pri))
            print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
            menu = int(input('Resposta: '))
        if pri < seg:
            print('\33[32mO maior números entre os escolhidos é {}.\33[m'.format(seg))
            print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
            menu = int(input('Resposta: '))
        if pri == seg:
            print('\33[32mOs números escolhidos são iguais, logo não tem um maior.\33[m')
            print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
            menu = int(input('Resposta: '))
    if menu == 4:
        pri = float(input('Digite um novo número: '))
        seg = float(input('Digite outro novo número: '))
        print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
        menu = int(input('Resposta: '))
if menu == 5:
    print('Até logo!')
else:
    print('\33[31mDados incorretos\33[m')
    print('De acordo com o menu abaixo, digite o que deseja fazer: \n[1] somar \n[2] multiplicar \n[3] maior \n[4] novos números \n[5] sair do programa')
    menu = int(input('Resposta: '))
