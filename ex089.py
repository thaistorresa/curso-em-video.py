# Crie um programa que leia nome e duas notas de
# vários alunos e guarde tudo em uma lista composta.
# No final, mostre um boletim contendo a média de
# cada um e permita que o usuário possa mostrar as
# notas de cada aluno individualmente.
aluno = []
lista = []
while True:
    nome = str(input('Nome: '))
    nota1 = float(input('Nota 1: '))
    nota2 = float(input('Nota 2: '))
    media = (nota1 + nota2)/2
    aluno.append(nome)
    aluno.append(nota1)
    aluno.append(nota2)
    aluno.append(media)
    #aluno.append([nome, [nota1, nota2], media])
    lista.append(aluno[:])
    aluno.clear()
    perg = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    while perg not in 'SN':
        perg = str(input('Dados inválidos! Quer continuar? [S/N] ')).upper().strip()[0]
    if perg in 'N':
        break
print('-=' * 30)
print(f'{'Nº':<5}{'NOME':<30}{'MÉDIA':>5}')
print('-' * 40)
for num, nom in enumerate(lista):
    print(f'{num:<5}{lista[num][0]:<30}{lista[num][3]:>5.1f}')
print('-' * 40)
while True:
    qual = int(input('Mostrar notas de qual aluno? (999 interrompe) '))
    if qual == 999:
        break
    if qual <= len(lista) - 1:
        print(f'Notas de {lista[qual][0]} são {lista[qual][1]:.1f} e {lista[qual][2]:.1f}')
        print('-' * 40)
print('FINALIZANDO...')
print('<<< VOLTE SEMPRE >>>')

