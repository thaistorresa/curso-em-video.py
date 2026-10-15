# Escreva um programa que converta uma temperatura digitando em graus Celsius e converta para graus Fahrenheit.
c = float(input('Digite a temperatura em graus:'))
f = (c * 1.8) + 32
print('A temperatura atual é {:.1f}ºC ou {:.1f}F' .format(c, f))
