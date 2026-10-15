# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo retângulo, calcule e mostre o comprimento da hipotenusa
import math
co = float(input('Digite o tamanho do cateto oposto:'))
ca = float(input('Digite o tamanho do cateto adjacente:'))
h = math.sqrt((co**2) + (ca**2))
# ou hi = math.hypot(co, ca)
print('O cateto oposto é igual a {}, o cateto adjacente é igual a {}, logo a hipotenusa é {}.' .format(co, ca, h))