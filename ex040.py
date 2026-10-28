# Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem final, de acordo com a média atingida:
# - média abaixo de 5.0: REPROVADO
# - média entre 5.0 e 6.9: RECUPERAÇÃO
# - média 7.0 ou superior: APROVADO
a1 = float(input('Digite a primeira nota: '))
a2 = float(input('Digite a segunda nota: '))
media = (a1 + a2) / 2
print('Sua média desse bimestre foi {:.1f}'.format(media))
if media < 5:
    print('\033[31mREPROVADO\033[m')
elif media >=7:
    print('\033[32mAPROVADO\033[m')
elif media >=5:
    print('\033[33mRECUPERAÇÃO\033[m')