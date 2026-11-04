# Crie um programa que leia uma frase qualquer e diga
# se ela é um palíndroma, desconsiderando os espaços.
# Ex.: APOS A SOPA; A SACADA DA CASA; A TORRE DA DERROTA;
# O LOBO AMA BOLO; ANOTARAM A DATA DA MARATONA.
frase = str(input('Digite uma frase (sem acentos): ').lower().strip())
separado = frase.split()
junto = ''.join(separado)

