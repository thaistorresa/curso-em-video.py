# Crie um programa que leia uma frase qualquer e diga
# se ela é um palíndromo, desconsiderando os espaços.
# Ex.: APOS A SOPA; A SACADA DA CASA; A TORRE DA
# DERROTA; O LOBO AMA O BOLO; ANOTARAM A DATA DA
# MARATONA.
frase = str(input('Digite uma frase (sem acentos): ').lower().strip())
separado = frase.split()
junto = ''.join(separado)
inverso = ''
'''ou inverso = junto[::-1] sem o for'''
for c in range(len(junto) - 1, -1, -1):
    inverso += junto[c]
print('O inverso de {} é {}.'.format(junto, inverso))
if inverso == junto:
    print('Essa frase é um palíndromo!')
else:
    print('Essa frase não é um palíndromo!')
