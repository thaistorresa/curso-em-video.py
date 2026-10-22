# Faça um programa que leia uma frase pelo teclado e mostre:
# Quantas vezes aparece a letra "A"
# Em que posição ela aparece a primeira vez
# Em que posição ela aparece a última vez
frase = str(input('Digite uma frase: ').strip()).lower()
print('Nessa frase escolhida a letra "A" aparece {} vezes.' .format(frase.count('a')))
print('Na primeira vez aparece na posição {}.' .format(frase.find('a') + 1))
print('E a última vez aparece em {};' .format(frase.rfind('a') + 1))
