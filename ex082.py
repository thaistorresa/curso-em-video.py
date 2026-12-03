# Crie um programa que vai ler vários números e
# colocar em uma lista. Depois disso, crie duas listas
# extras que vão conter apenas os valores pares e os
# valores ímpares digitados, respectivamente. Ao final,
# mostre o conteúdo das três listas geradas.
lista = []
pares = []
impares = []
while True:
    num = int(input('Digite um número: '))
    lista.append(num)
    perg = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    while perg not in 'SN':
        perg = str(input('Resposta inválida! Quer continuar? [S/N] ')).upper().strip()[0]
    if perg == 'N':
        break
print('-=' * 40)
print(f'A lista completa é {lista}')
for n in lista:
    if n % 2 == 0:
        pares.append(n)
    elif n % 2 == 1:
        impares.append(n)
print(f'A lista de pares é {pares}')
print(f'A lista de ímpares é {impares}')
