# Aprimore o desafio 093 para que ele funcione com
# vários jogadores, incluindo um sistema de
# visualização de detalhes do aproveitamento de cada
# jogador.
gols = []
dic = {}
jog = []
tot = qnt = 0
while True:
    print('-' * 40)
    dic['Nome'] = str(input('Nome do Jogador: '))
    quant = int(input('Quantas partidas ele jogou? '))
    for p in range(0, quant):
        part = int(input(f'Quantos gols na partida {p}? '))
        tot += part
        qnt += 1
        gols.append(part)
    dic['Gols'] = gols.copy()
    dic['Total'] = tot
    jog.append(dic.copy())
    gols.clear()
    tot = 0
    while True:
        cont = str(input('Quer continuar? [S/N] ')).upper().strip()[0]
        if cont in 'SN':
            break
        else:
            print('Erro! Responda apenas S ou N.')
    if cont in 'N':
        break
print('-=' * 40)
print(f'{'cod':<3} {'nome':<15} {'gols':^10} {'total':>5}')
print('-' * 40)
for i, v in enumerate(jog):
        print(f'{i:<3} {v['Nome']:<15} {str(v['Gols']):^10} {v['Total']:>5}')
print('-' * 40)
while True:
    qual = int(input('Mostrar dados de qual jogador? '))
    while (qual < 0 or qual >= len(jog)) and qual != 999:
        print(f'ERRO! Não existe jogador com código {qual}! Tente novamente')
        print('-' * 40)
        qual = int(input('Mostrar dados de qual jogador? '))
    if qual == 999:
        print('<< VOLTE SEMPRE >>')
        break
    else:
        print(f'-- LEVANTAMENTO DO JOGADOR {jog[qual]['Nome']}: ')
        for i, a in enumerate(jog):
            if i == qual:
                for b, c in enumerate(a['Gols']):
                    print(f'    No jogo {b} fez {c} gols.')