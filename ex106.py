# Faça um mini-sistema que utilize o Interactive Help
# do Python. O usuário vai digitar o comando e o
# manual vai aparecer. Quando o usuário digitar a
# palavra 'FIM', o programa se encerrará.
# OBS.: use cores.
while True:
    print('\33[97:42m~' * 40)
    print(f'{'SISTEMA DE AJUDA PyHELP':^40}')
    print('~' * 40)
    funcao = str(input('\33[mFunção ou Biblioteca > '))
    if funcao in 'FIMfim':
        print('\33[97:41m~' * 40)
        print(f'{'ATÉ LOGO!':^40}')
        print('~' * 40)
        break
    print('\33[97:44m~' * 40)
    print(f'{f'Acessando o manual do comando {funcao}':^40}')
    print('~' * 40)
    print('\33[30:107m', end='')
    help(funcao)


