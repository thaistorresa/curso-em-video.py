# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta pinta uma área de 2m².
h = float(input('Digite a altura da parede em metros:'))
l = float(input('Digite a largura da parede em metros:'))
print('A parede possui {:.2f}m de altura e {:.2f}m de largura. Sendo sua área igual a {:.2f}m², serão usados {:.2f}l de tinta para pintá-la.' .format(h, l, h*l, (h*l)/2))

