# Desenvolva um programa que pergunte a distância de uma viagem em KM.
# Calcule o preço da passagem, cobrando R$0,50 por Km para viagens de até 200Km e R$0,45 para viagens mais longas.
dist = float(input('Qual a distância da viagem em KM? '))
perto = dist * 0.50
longe = dist * 0.45
if dist <= 200:
    print('A passagem para essa distância custa R${:.2f}.'.format(perto))
else:
    print('A passagem para essa distância custa R${:.2f}.'.format(longe))