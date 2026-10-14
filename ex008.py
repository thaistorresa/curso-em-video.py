# Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.
m = float(input('Digite a medida em metros:'))
print('A medida em metros é {}m, em centímetros é {:.0f}cm e em milímetros é {:.0f}mm.' .format(m, m*100, m*1000))
