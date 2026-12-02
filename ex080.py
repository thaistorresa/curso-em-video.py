# Crie um programa onde o usuário possa digitar cinco
# valores numéricos e cadastre-os em uma lista, já
# na posição correta de inserção (sem usar o sort()).
# No final, mostre a lista ordenada na tela.
lista = []
for n in range(0, 5):
    num = int(input('Digite um valor: '))
    if n == 0 or num >= max(lista):
        lista.append(num)
        print(f'Adicionado ao final da lista...')
    elif num <= min(lista):
        lista.insert(0, num)
        print(f'Adicionado na posição 0 da lista...')
    elif min(lista) < num:
        lista.insert(1, num)
        print(f'Adicionado na posição 1 da lista...')
    elif lista[1] < num:
        lista.insert(2, num)
        print(f'Adicionado na posição 2 da lista...')
    elif lista[2] < num:
        lista.insert(3, num)
        print(f'Adicionado na posição 3 da lista...')
print('-=' * 40)
print(f'Os valores digitados em ordem foram {lista}')