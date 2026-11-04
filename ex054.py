# Crie um programa que leia o ano de nascimento de
# sete pessoas. No final, mostre quantas pessoas
# ainda não atingiram a maioridade e quantas já são
# maiores.
from datetime import date
for c in range(0, 6):
    nasc = int(input('Qual seu ano de nascimento? '))
    idade = date.today().year - nasc

