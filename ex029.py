# Escreva um programa que leia a velocidade de um carro.
# Se ele ultrapassar 80km/h, mostre uma mensagem dizendo que ele foi multado.
# A multa vai custar R$7,00 por cada Km acima do limite
vel = int(input('Qual a velocidade que você passou? '))
km = (vel - 80) * 7
if vel > 80:
    print('Você foi multado por exceder a velocidade máxima permitida! A multa será de R${:.2f}, boa sorte!'.format(km))
else:
    print('Muito bem, prossiga!')