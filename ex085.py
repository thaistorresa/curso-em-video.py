# Crie um programa onde o usuário possa digitar sete
# valores numéricos e cadastre-os em uma lista única
# que mantenha separados os valores pares e ímpares.
# No final, mostre os valores pares e ímpares em
# ordem crescente.
nume = []
par = []
impar = []
for c in range(1, 8):
    num = int(input(f'Digite o {c}º valor: '))
    if num % 2 == 0:
        par.append(num)
    elif num % 2 == 1:
        impar.append(num)
nume.append(par)
nume.append(impar)
par.sort()
impar.sort()
print('-=' * 40)
print(f'Os valores pares digitados foram: {par}')
print(f'Os valores ímpares digitados foram: {impar}')

