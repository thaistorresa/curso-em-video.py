# Faça um programa que leia um ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse triângulo.
import math
a = int(input('Digite o ângulo do triângulo:'))
seno = math.sin(a)
cos = math.cos(a)
tang = math.tan(a)
print('O ângulo do triângulo é {}º, assim seu seno é {}, o cosseno é {} e a tangente {}' .format(a, seno, cos, tang))
