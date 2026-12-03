# Crie um programa que vai ler vários números e
# colocar em uma lista. Depois disso, mostre:
# - quantos números foram digitados;
# - a lista de valores, ordenada de forma decrescente;
# - se o valor 5 foi digitado e está ou não na lista.
lista = []
while True:
    lista.append(int(input('Digite um valor: ')))
    perg = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    while perg not in 'SN':
        perg = str(input('Resposta inválida! Quer continuar? [S/N] ')).upper().strip()[0]
    if perg == 'N':
        break
print('-=' * 40)
print(f'Você digitou {len(lista)} elementos.')
lista.sort(reverse=True)
print(f'Os valores em ordem decrescente são {lista}')
if 5 in lista:
    print(f'O valor 5 faz parte da lista!')
else:
    print(f'O valor 5 não foi encontrado na lista!')
