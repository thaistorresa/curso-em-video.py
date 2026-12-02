# Faça um programa que leia 5 valores numéricos e
# guarde-os em uma lista. No final, mostre qual foi o
# maior e o menor valor digitado e as suas respectivas
# posições na lista.
lista = []
for l in range(0, 5):
    lista.append(int(input(f'Digite um valor para a Posição {l}: ')))
print('-=' * 40)
print(f'Você digitou os valores {lista}')
if lista.count(max(lista)) > 1:
        print(f'O maior valor digitado foi {max(lista)} nas posições ', end='')
        for posi, num in enumerate(lista):
            if num == max(lista):
                print(f'{posi}...', end='')
else:
    print(f'O maior valor digitado foi {max(lista)} na posição {lista.index(max(lista))}.')
if lista.count(min(lista)) > 1:
    print(f'\nO menor valor digitado foi {min(lista)} nas posições ', end='')
    for pos, nume in enumerate(lista):
        if nume == min(lista):
            print(f'{pos}...', end='')
else:
    print(f'O menor valor digitado foi {min(lista)} na posição {lista.index(min(lista))}.')


