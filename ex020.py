# O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos.
# Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.
import random
a1 = input('Digite o primeiro aluno: ')
a2 = input(' Digite o segundo aluno: ')
a3 = input('Digite o terceiro aluno: ')
a4 = input('Digite o quarto aluno: ')
lista = [a1, a2, a3, a4]
random.shuffle(lista)
print('Os alunos que vão apresentar são {}, {}, {} e {}. \n Sendo a ordem de apresentação {}.' .format(a1, a2, a3, a4, lista))