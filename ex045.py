# Crie um programa que faça o computador jogar Jokenpô com você.
from random import choice
from time import sleep
pc = ['pedra', 'papel', 'tesoura']
print('\033[35m-=\033[m' * 50)
print('\033[1mBora jogar Jokenpô, quero ver se você é o bichão!\033[m')
print('\033[35m-=\033[m' * 50)
escpc = choice(pc)
usu = str(input('Digite pedra, papel ou tesoura: ')).lower().strip()
print('\033[7;97mHORA DA VERDADE!!!!\033[m')
sleep(3)
if escpc == usu:
    print('Você escolheu {} e eu também, \033[33mEMPATE!\033[m'.format(usu))
elif usu == 'papel' and escpc == 'tesoura' or usu == 'pedra' and escpc == 'papel' or usu == 'tesoura' and escpc == 'pedra':
    print('\033[31mGANHEI! Toma essa\033[m \nEscolhi {} e você {}.'.format(escpc, usu))
elif usu == 'tesoura' and escpc == 'papel' or usu == 'papel' and escpc == 'pedra' or usu == 'pedra' and escpc == 'tesoura':
    print('\033[32mOK você me venceu!\033[m \nSei reconhecer uma derrota. \nEscolhi {} e você {}.'.format(escpc, usu))
else:
    print('\033[31mOpção inválida, tente novamente!\033[m')
