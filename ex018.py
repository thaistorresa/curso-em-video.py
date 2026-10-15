# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse triângulo.
import math
a = float(input('Digite o ângulo do triângulo:'))
rad = math.radians(a)
seno = math.sin(rad)
cos = math.cos(rad)
tang = math.tan(rad)
print('O ângulo do triângulo é {}º, assim seu seno é {:.2f}, o cosseno é {:.2f} e a tangente {:.2f}' .format(a, seno, cos, tang))
