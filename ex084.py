# Faça um programa que leia o nome e peso de várias
# pessoas, guardando tudo em uma lista. No final,
# mostre:
# a) quantas pessoas foram cadastradas;
# b) uma listagem com as pessoas mais pesadas;
# c) uma listagem com as pessoas mais leves.
pessoas = []
dados = []
maiorpeso = menorpeso = 0
maiores = []
menores = []
while True:
    dados.append(str(input('Nome: ')))
    dados.append(float(input('Peso: ')))
    pessoas.append(dados[:])
    dados.clear()
    perg = (str(input('Quer continuar? [S/N] '))).upper().strip()[0]
    while perg not in 'SN':
        perg = (str(input('Resposta inválido! Quer continuar? [S/N] '))).upper().strip()[0]
    if perg in 'N':
        break
for posicao, pessoa in enumerate(pessoas):
    if posicao == 0:
        maiorpeso = pessoa[1]
        menorpeso = pessoa[1]
    if maiorpeso < pessoa[1]:
        maiorpeso = pessoa[1]
    if menorpeso > pessoa[1]:
        menorpeso = pessoa[1]
for pessoa in pessoas:
    if pessoa[1] == maiorpeso:
        maiores.append(pessoa[0])
    if pessoa[1] == menorpeso:
        menores.append(pessoa[0])
print('-=' * 40)
print(f'Ao todo você cadastrou {len(pessoas)} pessoas.')
print(f'O maior peso foi de {maiorpeso:.1f}Kg. Peso de {maiores}')
print(f'O menor peso foi de {menorpeso:.1f}Kg. Peso de {menores}')
